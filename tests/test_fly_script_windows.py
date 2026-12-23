# this_file: tests/test_fly_script_windows.py
# SPDX-License-Identifier: Apache-2.0
"""The script windows in the Fly layout: they open, explain every control and close."""

from __future__ import annotations

import importlib
import runpy
import sys
from pathlib import Path
from types import ModuleType
from types import SimpleNamespace as NS

import pytest

pytest.importorskip("PySide6")
from PySide6 import QtCore, QtGui, QtWidgets

SCRIPTS = Path(__file__).resolve().parents[1] / "Scripts"
OWN = ("PythonQt", "fontlab", "fly", "fontlabapp", "fontlab_python_lessons")

#: script -> buttons that the action bar shows before Refresh, Close and the main one
WINDOWS = (
    "Tools/Font Name Encoding Audit",
    "Tools/Font Info Snapshot",
    "Tools/Localized Font Names",
    "Tools/Symbol Tag Search",
    "Tools/FontLab Qt Slot Reference",
    "Tools/Layer Metric Comparison",
    "Tools/Path Problem Report",
    "Tools/Kerning Copy Rules",
    "Text/Feature Code Draft",
    "Text/Font Handoff Letter",
    "Text/Font Review Notes",
    "Text/Script Snippet Notebook",
    "Tools/Glyph Snapshot Console",
    "Tools/Import Kerning Pair List",
    "Models/Glyph Inventory XML",
    "Windows/Glyph Snapshot Diff",
    "Contours/Node Table",
)
#: Windows that open from ``main()``
MAIN_WINDOWS = (
    "Widgets/Script Icon Browser",
    "Widgets/Script Palette Roles",
    "Dialogs/FontLab Script Scaffold Wizard",
    "Dialogs/Font Glyph Inventory Tabs",
    "Reports/Event Log",
    "Graphics/Glyph Variant Feature Graph",
    "Drawing/Glyph Outline SVG",
    "Drawing/Glyph SVG Reference",
    "Designer/Em Star Polygon",
    "Widgets/Glyph Sketch Pad",
)


def _ours(name: str) -> bool:
    return name.split(".")[0] in OWN


@pytest.fixture
def host(monkeypatch):
    """Real widgets behind the PythonQt names; a FontLab without an open font."""
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
    kept = {name: module for name, module in sys.modules.items() if _ours(name)}
    for name in kept:
        del sys.modules[name]
    gui = NS(**{n: getattr(m, n) for m in (QtGui, QtWidgets) for n in dir(m) if n[0] == "Q"})
    for name in ("QStringListModel", "QAbstractTableModel", "QSortFilterProxyModel"):
        setattr(gui, name, getattr(QtCore, name))
    binding = ModuleType("PythonQt")
    binding.QtCore, binding.QtGui = QtCore, gui
    binding.private = NS(QObject=QtCore.QObject)
    workspace = NS(currentPackage=None, currentFont=None)
    native = ModuleType("fontlab")
    native.flWorkspace = NS(instance=lambda: workspace)
    native.CurrentFont = lambda: None
    native.CurrentGlyph = lambda: None
    native.flItems = NS(instance=lambda: NS(qobject=NS()))
    sys.modules.update({"PythonQt": binding, "fontlab": native})
    windows = importlib.import_module("fontlabapp.fontui.fly_windows")
    scripting = importlib.import_module("fontlabapp.core.scripting")
    helps = importlib.import_module("fontlabapp.qt.help")
    monkeypatch.setattr(windows, "_main_window", lambda: None)
    monkeypatch.setattr(scripting, "current_package", lambda *args: None if args else object())
    yield NS(qt=NS(QtCore=QtCore, QtGui=gui), missing_help=helps.missing_help)
    app.sendPostedEvents(None, QtCore.QEvent.DeferredDelete)
    app.processEvents()
    for name in [name for name in sys.modules if _ours(name)]:
        del sys.modules[name]
    sys.modules.update(kept)


def value(widget, name: str):
    """Read a Qt property under PySide6 as PythonQt does."""
    found = getattr(widget, name)
    return found() if callable(found) else found


def load(name: str) -> dict:
    return runpy.run_path(str(SCRIPTS / f"{name}.py"))


@pytest.mark.parametrize("name", WINDOWS)
def test_show_when_no_font_is_open_then_window_has_help_and_closes(host, name):
    script = load(name)

    def no_scan(*args):
        raise ValueError("Open a font first.")

    script["show"].__globals__["Scan"] = no_scan  # Path Problem Report reads glyphs
    main_window = host.qt.QtGui.QWidget()
    window = script["show"](host.qt, main_window)
    assert script["_PANELS"] == [window], "the script keeps its window"
    assert window.status.text, "the bar always says something"
    assert host.missing_help(window.widget) == [], "every control has F1 help"
    window.close()
    assert window.closed, "the window closed"
    assert script["_PANELS"] == [], "a closed window is released"


CLEANUP = ("Tools/Symbol Tag Search", "Tools/Glyph Snapshot Console", "Text/Font Review Notes")


@pytest.mark.parametrize("name", CLEANUP)
def test_window_when_widget_destroyed_then_released(host, name):
    script = load(name)
    window = script["show"](host.qt, None)
    window.widget.destroyed.emit()
    assert script["_PANELS"] == [], "a destroyed window is released"


@pytest.mark.parametrize("name", CLEANUP)
def test_close_when_disconnect_refused_then_window_kept_for_retry(host, name):
    script = load(name)
    window = script["show"](host.qt, None)
    refused = (NS(disconnect=lambda slot: False), None)
    window.connections.append(refused)
    with pytest.raises(RuntimeError, match="disconnect refused"):
        window.close()
    assert script["_PANELS"] == [window], "a window that cannot close stays registered"
    window.connections.remove(refused)
    window.close()
    assert script["_PANELS"] == []


@pytest.mark.parametrize("name", CLEANUP)
def test_show_when_palette_fails_then_nothing_is_kept(host, monkeypatch, name):
    script = load(name)
    ui = importlib.import_module("fly.ap.ui")

    def fail(self):
        raise RuntimeError("cannot show")

    monkeypatch.setattr(ui.FlyPalette, "show", fail)
    with pytest.raises(RuntimeError, match="cannot show"):
        script["show"](host.qt, None)
    assert script["_PANELS"] == []


def test_show_task_when_key_reused_then_old_window_closes_and_dialog_registered(
    host, monkeypatch
):
    shells: list[NS] = []

    def show(title, routes, **options):
        routes[0].build(None)
        shells.append(NS(closed=False))
        shells[-1].close = lambda shell=shells[-1]: setattr(shell, "closed", True)
        return shells[-1]

    studio = importlib.import_module("fontlabapp.fontui.identity_tools")
    monkeypatch.setattr(studio, "show", show)
    monkeypatch.setattr(sys, "_fontlab_samples", {}, raising=False)
    helper = importlib.import_module("fontlab_python_lessons.script_window")
    first = helper.show_task(lambda parent: "dialog 1", "key", "Title")
    helper.show_task(lambda parent: "dialog 2", "key", "Title")
    assert first.closed and not shells[1].closed, "only the newest window stays"
    assert sys._fontlab_samples["key"] == "dialog 2", "scripts reach the dialog by key"


def test_scale_window_when_previewed_then_create_waits_for_the_tick(host, monkeypatch):
    package = NS(id=1, fgId=2, master="Regular", masters=["Regular"])
    guards = importlib.import_module("fly.ap.core.edit_guards")
    scripting = importlib.import_module("fly.ap.core.scripting")
    angles = importlib.import_module("fly.ap.masters.angles.model")
    monkeypatch.setattr(scripting, "current_package", lambda *args: package)
    monkeypatch.setattr(guards, "require_selection_window", lambda window: None)
    monkeypatch.setattr(scripting, "names_font_window_selection", lambda **kw: ["a"])
    monkeypatch.setattr(angles, "capture", lambda font: NS(angles=[("Regular", 0.0)]))
    script = load("Drawing/Scale With Stem Compensation")
    window_type = script["panel_type"]()
    row = {"name": "a", "master": "Regular", "target": "Regular.scaled", "note": "", "advance": 5}
    window_type.preview_scale.__globals__["make_plan"] = lambda *args: {"rows": [row]}
    window = window_type()
    create = lambda: window.apply_button.isEnabled()
    assert host.missing_help(window.widget) == [], "every control has F1 help"
    assert not create(), "nothing is planned yet"
    window.preview_scale()
    assert not create(), "the plan is not confirmed"
    assert value(window.status, "text").startswith("1 layers planned.")
    window.confirm_box.setChecked(True)
    assert create()
    window.suffix_field.setText(".small")
    assert not create() and window.plan_data is None, "an edit drops the plan"
    window.close()
    assert window.closed


def test_draft_when_edited_then_stays_open_until_discarded(host):
    script = load("Text/Font Review Notes")
    window = script["show"](host.qt, None)
    window.editor.setPlainText("- [ ] check")
    with pytest.raises(RuntimeError, match="Unsaved draft"):
        window.close()
    assert script["_PANELS"] == [window], "an unsaved draft is kept"
    window.discard()
    assert script["_PANELS"] == [], "Discard and Close releases it"


def test_draft_when_exported_then_file_holds_the_text_and_close_is_allowed(host, tmp_path):
    script = load("Text/Font Review Notes")
    window = script["show"](host.qt, None)
    window.editor.setPlainText("- [ ] check")
    window.destination.setText(str(tmp_path / "notes.md"))
    window.save()
    assert (tmp_path / "notes.md").read_text(encoding="utf-8") == "- [ ] check"
    window.close()
    assert window.closed


def test_names_when_translation_is_edited_then_close_is_refused(host):
    script = load("Tools/Localized Font Names")
    window = script["show"](host.qt, None)
    window.family_field.setText("Rodzina")
    with pytest.raises(RuntimeError, match="Export or discard"):
        window.close()
    window.discard_close()
    assert script["_PANELS"] == [], "Discard and Close releases it"


@pytest.fixture
def opened(host, monkeypatch):
    """``main()`` of a script, with ``fly.qt`` and ``fly.ap.fontlab`` as in FontLab."""
    fly = importlib.import_module("fly")
    ap = importlib.import_module("fly.ap")
    monkeypatch.setattr(fly, "qt", host.qt, raising=False)
    monkeypatch.setattr(ap, "fontlab", sys.modules["fontlab"], raising=False)
    sys.modules["fly.qt"] = host.qt
    def run(name):
        main = load(name)["main"]
        if "palette_report" in main.__globals__:  # PySide refuses the integer roles
            main.__globals__["palette_report"] = lambda palette, qpalette: "report"
        if "current_svg" in main.__globals__:  # the UPM comes from a native font
            main.__globals__["current_svg"] = lambda *args: "<svg/>"
        return main()

    return run


@pytest.mark.parametrize("name", MAIN_WINDOWS)
def test_main_when_run_then_window_has_help_and_closes(host, opened, name):
    window = opened(name)
    assert host.missing_help(window.widget) == [], "every control has F1 help"
    window.close()
    assert window.closed, "the window closed"


def test_wizard_when_names_are_given_then_source_names_them(opened):
    window = opened("Dialogs/FontLab Script Scaffold Wizard")
    window.class_name.setText("Kern")
    window.preview_source()
    assert "class Kern" in window.output.toPlainText()
    window.close()


def test_event_log_when_nodes_are_selected_then_count_is_printed(opened, capsys):
    window = opened("Reports/Event Log")
    assert "Event Log started" in capsys.readouterr().out
    window._state_changed("nodesSelected")([1, 2])
    window.check()
    assert "Node selection: 2" in capsys.readouterr().out
    window.close()
    assert "Event Log stopped" in capsys.readouterr().out
