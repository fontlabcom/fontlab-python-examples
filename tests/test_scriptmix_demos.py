# this_file: tests/test_scriptmix_demos.py
"""Exercise the Scriptmix teaching menus with local Fly doubles."""

import ast
import os
import runpy
import subprocess
import sys
from importlib import import_module
from pathlib import Path
from types import ModuleType, SimpleNamespace
from unittest.mock import Mock, call

import pytest
from module_doubles import install_module

SCRIPTS = Path(__file__).resolve().parents[1] / "Scripts"
LABS = {
    "Anchor and Component Inspector": "anchor_components",
    "Designspace Source Comparison": "source_comparison",
    "Detached Transform Preview": "detached_transform",
    "Feature Source and Proof": "feature_proof",
    "Font Info and Vertical Metrics": "font_info_metrics",
    "Glyph Browser and Metrics": "glyph_metrics",
    "Interpolation Preview": "interpolation_preview",
    "Kerning Group Explorer": "kerning_groups",
    "Kerning Proof Workbench": "kerning_proof",
    "Master Compatibility Browser": "master_compatibility",
    "Master Width Comparison": "master_width_comparison",
    "Node Counts Across Masters": "node_counts_masters",
    "Open Fonts and Master Overview": "open_fonts_overview",
    "Representation and Notification Explorer": "representation_notifications",
    "Tabular Width Audit": "tabular_audit",
    "UFO Roundtrip Inspector": "ufo_roundtrip",
    "Unicode and Glyph Order Explorer": "unicode_order",
}


@pytest.mark.parametrize(
    "path", sorted((SCRIPTS / "Font UI Lab").glob("*.py")), ids=lambda p: p.stem
)
def test_lab_imports_fly_lazily_and_resolves_real_app_show(monkeypatch, path):
    tree = ast.parse(path.read_bytes())
    assert not any(isinstance(node, (ast.Import, ast.ImportFrom)) for node in tree.body)
    module = (
        "batch_recipes"
        if path.stem == "Batch UFO Recipe Workbench"
        else LABS[path.stem]
    )
    siblings = SCRIPTS.parents[1]
    app = Path(
        os.environ.get(
            "EXAMPLES_APP_SOURCE", siblings / "fontlab-fontlabapp/src/fontlabapp"
        )
    )
    monkeypatch.syspath_prepend(str(app.parent))
    monkeypatch.syspath_prepend(str(siblings / "fontlab-fly/src"))
    loaded = import_module("fly.ap.fontui." + module)
    assert callable(loaded.show)
    assert loaded.show is import_module("fontlabapp.fontui." + module).show


@pytest.mark.parametrize("title,module", LABS.items())
@pytest.mark.parametrize("font", [None, object()])
@pytest.mark.parametrize("route", ["inspection", "__main__"])
def test_lab_captures_one_world_or_current_font(
    monkeypatch, title, module, font, route
):
    factory, show = Mock(), Mock()
    world = factory.return_value
    world.CurrentFont.return_value = font
    install_module(monkeypatch, "fly", ModuleType("fly"))
    install_module(monkeypatch, "fly.fp.world", SimpleNamespace(FontWorld=factory))
    install_module(monkeypatch, "fly.ap.fontui." + module, SimpleNamespace(show=show))
    path = SCRIPTS / "Font UI Lab" / f"{title}.py"
    menu = runpy.run_path(str(path), run_name=route)
    if route == "inspection":
        factory.assert_not_called()
        show.assert_not_called()
        assert menu["main"]() is show.return_value
    factory.assert_called_once_with()
    if module in {"tabular_audit", "open_fonts_overview"}:
        world.CurrentFont.assert_not_called()
        show.assert_called_once_with(world)
    else:
        world.CurrentFont.assert_called_once_with()
        show.assert_called_once_with(font)


@pytest.mark.parametrize("failure", ["capture", "show"])
def test_interpolation_preview_propagates_failures(monkeypatch, failure):
    world, show = Mock(), Mock(side_effect=RuntimeError("show failed"))
    if failure == "capture":
        world.CurrentFont.side_effect = RuntimeError("capture failed")
    install_module(monkeypatch, "fly", ModuleType("fly"))
    install_module(
        monkeypatch, "fly.fp.world", SimpleNamespace(FontWorld=lambda: world)
    )
    install_module(
        monkeypatch, "fly.ap.fontui.interpolation_preview", SimpleNamespace(show=show)
    )
    with pytest.raises(RuntimeError, match=f"{failure} failed"):
        runpy.run_path(
            str(SCRIPTS / "Font UI Lab/Interpolation Preview.py"), run_name="__main__"
        )
    world.CurrentFont.assert_called_once_with()
    assert show.call_count == (1 if failure == "show" else 0)


@pytest.mark.parametrize(
    "path,module,entry",
    [
        ("Contours/TGlyph Window", "fontui.tglyph", "show_tglyph"),
        ("Font UI Lab/Batch UFO Recipe Workbench", "fontui.batch_recipes", "show"),
        ("Names/Glyph Browser", "studios.glyph_browser.app", "show"),
        ("Proof/Character Map", "glyphs.character_map.model", "show"),
        ("Reports/Categories to XML Lib Key", "features.categories.model", "show"),
        ("Reports/Dump to Svg Path Commands", "contours.svg_path.model", "show"),
        ("Utilities/Text Holder", "proof.text_holder.model", "show"),
        ("Tools/Find Font Source Files", "qt.find_files.model", "show"),
        ("Tools/Font Reference Image Viewer", "qt.images.viewer.model", "show"),
    ],
)
def test_launcher_is_lazy_and_dispatches_once_per_run(monkeypatch, path, module, entry):
    show = Mock()
    install_module(monkeypatch, "fly", ModuleType("fly"))
    install_module(monkeypatch, "fly.ap." + module, SimpleNamespace(**{entry: show}))
    args = ()
    if module == "features.categories.model":
        info = SimpleNamespace(glyph_categories=Mock())
        install_module(monkeypatch, "fly.gp.glyphsapp.glyph_info", info)
        args = (info.glyph_categories,)
    source = str(SCRIPTS / f"{path}.py")
    menu = runpy.run_path(source, run_name="inspection")
    show.assert_not_called()
    owner = menu["main"]()
    if not path.startswith(("Reports/", "Tools/")):
        assert owner is show.return_value
    runpy.run_path(source, run_name="__main__")
    assert show.call_args_list == [call(*args), call(*args)]


def test_tglyph_reports_missing_app(monkeypatch, capsys):
    install_module(monkeypatch, "fly", ModuleType("fly"))
    install_module(monkeypatch, "fly.ap.fontui.tglyph", None)
    menu = runpy.run_path(str(SCRIPTS / "Contours/TGlyph Window.py"))
    assert menu["main"]() is None
    output = capsys.readouterr().out
    assert "fontlab-fontlabapp[fontport]" in output and "fontlab-fly" in output


class Dialog:
    def __init__(self, parent, *args):
        self.root = Mock()
        self.glyphs = self.masters = ()
        self.subtitle = Mock()
        self.package = None
        self.setMinimumWidth = Mock()
        self.setWindowTitle = Mock()
        self._connect = Mock()

    def initial_refresh(self):
        self.refresh()


@pytest.mark.parametrize(
    "path,key",
    [
        ("Components/Count Badges", "components_count_badges"),
        ("Masters/Master Switcher", "masters_switcher_palette"),
        ("Reports/Sidebearing Direction Marker", "canvas_right_sidebearing_line"),
    ],
)
def test_panel_builds_under_its_own_registry_key(monkeypatch, path, key, capsys):
    ap = ModuleType("fly.ap")
    ap.fontlab = Mock()
    ap.fontlab.flWorkspace.instance().currentPackage = None
    gui = Mock(QDialog=Dialog)
    gui.QApplication.instance().allWidgets.return_value = []
    gui.QScrollArea().viewport().width = 600
    scripting = Mock()
    scripting.components_dialog_type.return_value = Dialog
    scripting.master_switcher_dialog_type.return_value = Dialog
    scripting.canvas_rsb_dialog_type.return_value = Dialog
    scripting.components_snapshot_refresh.side_effect = lambda method: method
    scripting.masters_snapshot_refresh.side_effect = lambda method: method
    scripting.show_script_dialog.side_effect = lambda panel, key: panel(None)
    install_module(monkeypatch, "fly", ModuleType("fly"))
    install_module(monkeypatch, "fly.ap", ap)
    install_module(monkeypatch, "fly.ap.core.scripting", scripting)
    install_module(monkeypatch, "fly.qt", SimpleNamespace(QtCore=Mock(), QtGui=gui))
    install_module(monkeypatch, "fly.ap.ui", SimpleNamespace(set_help=Mock()))
    hosted = Mock(side_effect=lambda panel, key, title, **route: panel(None))
    install_module(
        monkeypatch,
        "fontlab_python_lessons.script_window",
        SimpleNamespace(show_task=hosted),
    )
    menu = runpy.run_path(str(SCRIPTS / f"{path}.py"))
    scripting.canvas_rsb_dialog_type.assert_not_called()
    scripting.show_script_dialog.assert_not_called()
    panel = menu["main"]()
    if path == "Reports/Sidebearing Direction Marker":
        scripting.show_script_dialog.assert_called_once_with(type(panel), key)
    else:
        hosted.assert_called_once_with(
            type(panel), key, menu["TITLE"], refresh="refresh", preview=None
        )
    if path == "Components/Count Badges":
        panel.status.setText.assert_called_once_with("0 of 0 glyphs use components")
    elif path == "Masters/Master Switcher":
        panel.build()
        panel.populate_buttons([("Regular", ""), ("Bold", "700")])
        assert list(panel.buttons) == ["Regular", "Bold"]
    elif path == "Reports/Sidebearing Direction Marker":
        assert "foreground" in menu["__doc__"].lower() and "Close" in menu["__doc__"]
        assert menu["TITLE"] == "Sidebearing Direction Marker" and menu["KEY"] == key
        assert type(panel) is Dialog
        scripting.canvas_rsb_dialog_type.assert_called_once_with()
        runpy.run_path(str(SCRIPTS / f"{path}.py"), run_name="__main__")
        assert scripting.canvas_rsb_dialog_type.call_count == 2
        assert scripting.show_script_dialog.call_args_list == [call(Dialog, key)] * 2


FRESH = """
import runpy, sys
from types import ModuleType
from unittest.mock import MagicMock
from PySide6 import QtCore, QtGui, QtWidgets

app = QtWidgets.QApplication([])
qt = ModuleType("PythonQt")
qt.QtCore, qt.QtGui = QtCore, ModuleType("PythonQt.QtGui")
for module in (QtGui, QtWidgets):
    for name in dir(module):
        if name[0] == "Q":
            setattr(qt.QtGui, name, getattr(module, name))
qt.private = MagicMock()
native = MagicMock()
native.flWorkspace.instance().currentPackage = None
native.flItems.instance().qobject = object()
native.MainWindow = lambda: None
sys.modules.update({"PythonQt": qt, "PythonQt.QtGui": qt.QtGui, "PythonQt.QtCore": QtCore,
                    "fontlab": native, "fontgate": MagicMock()})
menu = runpy.run_path(sys.argv[1])
window = menu["main"]()
print("opened", window.title)
window.close()
"""


def test_event_log_opens_in_a_fresh_process():
    """No other script has loaded the App helpers yet."""
    siblings = SCRIPTS.parents[1]
    paths = [siblings / f"fontlab-{name}/src" for name in ("fly", "fontlabapp")]
    paths.append(SCRIPTS.parent / "lessons/src")
    done = subprocess.run(
        [sys.executable, "-c", FRESH, str(SCRIPTS / "Reports/Event Log.py")],
        env={**os.environ, "QT_QPA_PLATFORM": "offscreen", "PYTHONPATH": os.pathsep.join(map(str, paths))},
        capture_output=True,
        text=True,
        check=False,
    )
    assert done.returncode == 0, done.stderr
    assert "opened Event Log" in done.stdout
