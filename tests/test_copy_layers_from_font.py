# this_file: tests/test_copy_layers_from_font.py
"""Run the menu's Mask preview and copy with FontLab 9.2 layer views."""

import os
import runpy
import sys
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import Mock

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "Scripts/Tools/Copy Layers From Font.py"


class Layer(NS):
    @property
    def hasEmbeddedMask(self):
        return bool(self.mask)

    def getMaskLayer(self, create):
        return View(self) if create or self.mask else None


class View:
    isGeometryView = isMaskLayer = isService = True
    autoLayer = False

    def __init__(self, owner):
        self.ownerLayer = owner
        self.shapes = owner.mask
        self.addShape, self.removeShape = self.shapes.append, self.shapes.remove

    def __getattr__(self, name):
        return getattr(self.ownerLayer, name)

    def __eq__(self, other):
        return self.id == other.id


def shape(name):
    matrix = NS(**{f"m{i}{j}": float for i in "123" for j in "123"})
    return NS(
        name=name,
        isComponent=False,
        contours=[],
        transform=matrix,
        shapeData=NS(name=name, note=""),
        clone=lambda: shape(name),
    )


def font(fid):
    layer = Layer(
        name="Regular",
        id=fid,
        isNull=False,
        isService=False,
        isLocked=False,
        isMaskLayer=False,
        autoLayer=False,
        hasHints=False,
        hasTTH=False,
        guidelines=[],
        metricsLeft="",
        metricsRight="",
        metricsWidth="",
        anchors=[NS(name="top", point=NS(x=lambda: fid, y=lambda: fid))],
        advanceWidth=500 + fid,
        shapes=[shape(str(fid))],
        mask=[],
        changed=Mock(),
        update=Mock(),
    )
    glyph = NS(name="A", isNull=False, layers=[layer])
    glyph.findLayer = lambda name: next(
        (item for item in glyph.layers if item.name == name), None
    )
    layer.glyph = glyph
    glyph.removeLayer = lambda target: (
        None if isinstance(target, View) else glyph.layers.remove(target)
    )
    return NS(
        id=fid,
        fgId=fid,
        path="",
        info=NS(unitsPerEm=1000),
        findName=lambda name: glyph,
    )


@pytest.fixture(scope="module", autouse=True)
def isolate_app_imports():
    """Other menu tests install their own Fly packages and submodules."""
    loaded = set(sys.modules)
    yield
    for name in set(sys.modules) - loaded:
        if name.startswith(("fly.ap.", "fontlabapp.")):
            del sys.modules[name]


@pytest.fixture
def menu(monkeypatch):
    app = Path(
        os.environ.get(
            "EXAMPLES_APP_SOURCE", ROOT.parent / "fontlab-fontlabapp/src/fontlabapp"
        )
    )
    monkeypatch.syspath_prepend(str(app.parent))
    monkeypatch.syspath_prepend(str(ROOT.parent / "fontlab-fly/src"))
    import fly
    import fly.ap.core.history.glyphs as history
    from fly.ap.core import scripting

    src, dst = font(1), font(2)
    src.findName("A").layers[0].anchors.clear()
    native = NS(
        flLayer=lambda: NS(anchors=[]),
        AllFonts=lambda: [src, dst],
        flPackage=lambda p: p,
        flWorkspace=NS(instance=lambda: NS(packages=lambda: [src, dst])),
    )
    qt = NS(QtGui=NS(QDialog=object), QtCore=NS())
    monkeypatch.setitem(sys.modules, "PythonQt", qt)
    monkeypatch.setitem(sys.modules, "fontlab", native)
    monkeypatch.setitem(vars(fly), "qt", qt)
    monkeypatch.setitem(vars(fly), "fl", native)
    monkeypatch.setattr(scripting, "current_package", lambda: dst)
    monkeypatch.setattr(history, "scan_auto_facts", lambda pkg: history.auto_facts([]))
    show = Mock()
    monkeypatch.setattr(scripting, "show_script_dialog", show)
    # The layout needs real Qt; the App tests check it.
    hosting = NS(show_hosted=lambda kind, key, layout: show(kind, key))
    monkeypatch.setitem(sys.modules, "fontlabapp.fontui.hosting", hosting)
    layouts = NS(copy_layers=None)
    monkeypatch.setitem(sys.modules, "fontlabapp.fontui._window_layouts", layouts)
    runpy.run_path(str(SCRIPT), run_name="__main__")
    dialog, key = show.call_args.args
    assert key == "copy_layers_from_font"
    panel = dialog.__new__(dialog)
    panel.names, panel.destination_id, panel.source_ids = ["A"], 2, [1]
    panel.source_picker, panel.mode_picker = NS(currentIndex=0), NS(currentText="Mask")
    panel.mapping_table = NS(rowCount=1, item=lambda *args: NS(text=lambda: "Regular"))
    panel.suffix_field = NS(text="")
    panel.status, panel.confirm_box, panel.preview_field = Mock(), Mock(), Mock()
    glyph = dst.findName("A")
    body = glyph.layers[0]

    def commit(title, layers, owners, mutate, **kwargs):
        assert len(layers) == 1 and layers[0] is body
        assert owners == [glyph] and kwargs["window"] == dst.id
        assert mutate() == []
        assert kwargs["read_back"]() == []
        return NS(mismatches=(), pending_note="", pending_updates=())

    monkeypatch.setattr(history, "commit", commit)
    return panel, body


@pytest.mark.parametrize("existing", [True, False])
def test_mask_when_embedded_then_only_outlines_change(menu, existing):
    panel, body = menu
    if existing:
        body.mask.append(shape("old"))
    before = body.shapes[:], body.anchors[:], body.advanceWidth
    panel.preview_copy()
    (row,) = panel.plan_data["rows"]
    assert row["note"] == ""
    assert (row["before"] is not None) is existing
    panel.copy_rows()
    assert [s.name for s in body.mask] == ["1"]
    assert (body.shapes, body.anchors, body.advanceWidth) == before
    body.changed.assert_called_once_with()


@pytest.mark.parametrize("flag", ["isLocked", "autoLayer"])
def test_mask_when_owner_protected_then_kept(menu, flag):
    panel, body = menu
    body.mask.append(shape("kept"))
    setattr(body, flag, True)
    panel.preview_copy()
    assert "automatic, locked" in panel.plan_data["rows"][0]["note"]
    panel.copy_rows()
    assert [s.name for s in body.mask] == ["kept"]
    body.changed.assert_not_called()


def test_mask_when_separate_service_layer_then_kept(menu):
    panel, body = menu
    mask = NS(
        name="mask.Regular",
        isMaskLayer=True,
        isService=True,
        isLocked=False,
        isNull=False,
        autoLayer=False,
    )
    body.glyph.layers.append(mask)
    body.getMaskLayer = lambda create: mask
    panel.preview_copy()
    assert "service layer" in panel.plan_data["rows"][0]["note"]
    panel.copy_rows()
    body.changed.assert_not_called()


def test_mask_when_edited_after_preview_then_refused(menu):
    panel, body = menu
    body.mask.append(shape("old"))
    panel.preview_copy()
    body.mask[0] = shape("edited")
    with pytest.raises(ValueError, match="Preview again"):
        panel.copy_rows()
    assert body.mask[0].name == "edited"
    body.changed.assert_not_called()
