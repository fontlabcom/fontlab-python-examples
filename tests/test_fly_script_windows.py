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
from PySide6 import QtCore, QtGui, QtTest, QtWidgets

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


# --- the review of issue 281 --------------------------------------------------------
def press(widget, key) -> None:
    """A real key press on the control, as from the keyboard."""
    QtTest.QTest.keyClick(widget, key)


@pytest.fixture
def registry(monkeypatch):
    monkeypatch.setattr(sys, "_fontlab_samples", {}, raising=False)
    return sys._fontlab_samples


@pytest.mark.parametrize("name", MAIN_WINDOWS)
def test_escape_when_pressed_then_window_closes_and_is_forgotten(opened, registry, name):
    window = opened(name)
    press(window.widget, QtCore.Qt.Key_Escape)
    assert window.closed, "Escape closes the window"
    assert registry == {}, "a closed window is forgotten"


def test_escape_when_draft_is_unsaved_then_window_stays_and_says_why(host):
    script = load("Text/Font Review Notes")
    window = script["show"](host.qt, None)
    window.editor.setPlainText("- [ ] check")
    press(window.widget, QtCore.Qt.Key_Escape)
    text = value(window.status, "text")
    assert not window.closed and text.startswith("Close incomplete: Unsaved draft"), text
    assert ".." not in text, text
    window.discard()


def test_names_when_close_is_refused_then_message_has_no_double_period(host):
    window = load("Tools/Localized Font Names")["show"](host.qt, None)
    window.family_field.setText("Rodzina")
    window.close_button.click()
    text = value(window.status, "text")
    assert not window.closed and "Export or discard" in text and ".." not in text, text
    window.discard_close()


def test_names_when_discard_cannot_close_then_status_says_so(host):
    window = load("Tools/Localized Font Names")["show"](host.qt, None)
    refused = (NS(disconnect=lambda slot: False), None)
    window.connections.append(refused)
    window.discard.click()
    assert "disconnect refused" in value(window.status, "text"), "no error leaves the slot"
    window.connections.remove(refused)
    window.close()


def shown_window(closes: list):
    """A window double: ``closes`` holds the error for each coming ``close``."""

    def close() -> None:
        error = closes.pop(0) if closes else None
        if error is not None:
            raise error
        done = getattr(window, "on_closed", None)
        if done is not None:
            done()

    window = NS(close=close)
    return window


@pytest.fixture
def palette(monkeypatch, host, registry):
    """``show_window`` with a palette that fails while ``state.error`` is set."""
    state = NS(error=None, options=[], registry=registry)
    ui = importlib.import_module("fly.ap.ui")

    class Palette:
        def __init__(self, window, **options):
            state.options.append(options)

        def show(self):
            if state.error is not None:
                raise state.error

    monkeypatch.setattr(ui, "FlyPalette", Palette)
    state.show = importlib.import_module("fontlab_python_lessons.script_window").show_window
    return state


def test_show_window_when_show_and_close_fail_then_first_error_and_window_kept(palette):
    palette.error = RuntimeError("cannot show")
    window = shown_window([RuntimeError("disconnect refused")])
    with pytest.raises(RuntimeError, match="cannot show"):
        palette.show(window, "key")
    assert palette.registry == {"key": window}, "the next run can close it"
    palette.error = None
    second = palette.show(shown_window([]), "key")
    assert palette.registry == {"key": second}


def test_show_window_when_old_window_refuses_then_it_stays_registered(palette):
    first = palette.show(shown_window([RuntimeError("Unsaved")]), "key")
    with pytest.raises(RuntimeError, match="Unsaved"):
        palette.show(shown_window([]), "key")
    assert palette.registry == {"key": first}
    assert palette.options[0] == {"escape": True}


@pytest.mark.parametrize("name", CLEANUP[:2])
def test_show_when_palette_fails_and_close_is_refused_then_window_kept(host, monkeypatch, name):
    script = load(name)
    ui = importlib.import_module("fly.ap.ui")
    refused = (NS(disconnect=lambda slot: False), None)

    def fail(self):
        self.fly.connections.append(refused)
        raise RuntimeError("cannot show")

    monkeypatch.setattr(ui.FlyPalette, "show", fail)
    with pytest.raises(RuntimeError, match="cannot show"):
        script["show"](host.qt, None)
    (window,) = script["_PANELS"]
    window.connections.remove(refused)
    window.close()
    assert script["_PANELS"] == [], "a later Close releases it"


def test_show_task_when_old_window_refuses_then_it_is_still_known(host, monkeypatch, registry):
    studio = importlib.import_module("fontlabapp.fontui.identity_tools")
    helper = importlib.import_module("fontlab_python_lessons.script_window")
    closes = [RuntimeError("Unsaved")]
    shells = [shown_window(closes), shown_window([])]

    def show(title, routes, **options):
        routes[0].build(None)
        return shells.pop(0)

    monkeypatch.setattr(studio, "show", show)
    first = helper.show_task(lambda parent: "dialog 1", "key", "Title")
    with pytest.raises(RuntimeError, match="Unsaved"):
        helper.show_task(lambda parent: "dialog 2", "key", "Title")
    assert registry == {"key": "dialog 1", "key.window": first}, "the old window is not lost"
    second = helper.show_task(lambda parent: "dialog 2", "key", "Title")
    assert registry == {"key": "dialog 2", "key.window": second}
    second.close()
    assert registry == {}, "a closed window is forgotten"


def test_wizard_when_a_name_changes_then_old_source_is_gone(opened):
    window = opened("Dialogs/FontLab Script Scaffold Wizard")
    for field in (window.class_name, window.title_edit):
        window.preview_source()
        assert window.output.toPlainText()
        field.setText("Changed")
        assert window.output.toPlainText() == "", "outdated source cannot be copied"
        assert "Preview" in value(window.status, "text")
    window.close()


def test_icon_browser_when_a_read_fails_then_status_says_so(opened):
    window = opened("Widgets/Script Icon Browser")
    window.icons.addItem("SP_DirIcon")
    window.enum_names = 5  # any unexpected error
    window.icons.setCurrentRow(0)
    assert value(window.status, "text").startswith("Error:")
    window.close()


def test_scan_when_an_unexpected_error_comes_then_timer_stops(host):
    script = load("Tools/Path Problem Report")

    class Scan:
        def __init__(self, extent):
            pass

        def progress(self):
            return "Scanning"

        def step(self):
            raise TypeError("native object is gone")

    script["show"].__globals__["Scan"] = Scan
    window = script["show"](host.qt, None)
    assert window.scan_timer.isActive()
    window.scan_timer.timeout.emit()
    assert not window.scan_timer.isActive(), "the scan does not repeat the error"
    assert "native object is gone" in value(window.status, "text")
    window.close()


def test_event_log_when_run_again_then_old_log_stops_first(opened, registry, capsys):
    first = opened("Reports/Event Log")
    second = opened("Reports/Event Log")
    lines = [line.split("] ")[1] for line in capsys.readouterr().out.splitlines()]
    lines = [line for line in lines if line.startswith("Event Log")]
    assert lines == ["Event Log started", "Event Log stopped", "Event Log started"]
    assert first.closed and registry == {"report_event_log": second}
    second.close()


def test_event_log_when_opening_fails_then_nothing_stays_connected(opened, monkeypatch):
    class Items(QtCore.QObject):
        historyChanged = QtCore.Signal()

    items = Items()
    native = sys.modules["fontlab"]
    monkeypatch.setattr(native, "flItems", NS(instance=lambda: NS(qobject=items)))
    script = load("Reports/Event Log")
    signal = QtCore.SIGNAL("historyChanged()")
    made = script["event_log_type"]()
    window = made(emit=lambda line: None)
    assert items.receivers(signal) == 1
    window.close()

    def fail(line):
        raise RuntimeError("no Output panel")

    with pytest.raises(RuntimeError, match="no Output panel"):
        made(emit=fail)
    assert items.receivers(signal) == 0, "FontLab must not call a window that is gone"


@pytest.mark.parametrize("name", ("Tools/Localized Font Names", "Tools/Font Info Snapshot"))
def test_report_when_font_opens_later_then_no_empty_preview_area(host, monkeypatch, name):
    scripting = importlib.import_module("fontlabapp.core.scripting")
    known = scripting.current_package
    monkeypatch.setattr(scripting, "current_package", lambda *args: None)
    window = load(name)["show"](host.qt, None)
    monkeypatch.setattr(scripting, "current_package", known)
    window.refresh_button.click()
    assert window.export.isVisible(), "the controls are there after Refresh"
    assert window.preview is None and not window.preview_box.isVisible()
    window.close()


def test_drawing_when_font_opens_later_then_it_is_visible(host, opened, monkeypatch):
    scripting = importlib.import_module("fontlabapp.core.scripting")
    known = scripting.current_package
    monkeypatch.setattr(scripting, "current_package", lambda *args: None)
    window = opened("Drawing/Glyph Outline SVG")
    monkeypatch.setattr(scripting, "current_package", known)
    window.refresh_button.click()
    assert window.viewer.isVisible(), "the drawing appears with the controls"
    window.close()


@pytest.fixture
def nodes(host):
    """Node Table over two nodes that a fake capture returns."""
    script = load("Contours/Node Table")
    names = script["show"].__globals__
    row = lambda index, x: names["NodeRow"](
        **{
            **dict.fromkeys(names["NodeRow"].__dataclass_fields__),
            "key": (0, 0, index), "x": x, "y": 1.0, "kind": "on",
            "kept": "", "selected": False, "node": object(),
        }
    )
    state = NS(rows=(row(0, 10.0), row(1, 20.0)), reads=0)

    def capture(native=None, *, facts=None):
        state.reads += 1
        return names["Snapshot"](("glyph", state.reads), state.rows, None, None, None, None)

    names["capture_nodes"] = capture
    names["int"] = lambda number: number  # PySide6 has no int(flags)
    state.window = script["show"](host.qt, None)
    state.cell = lambda: value(state.window.node_table.item(0, 3), "text")
    yield state
    state.window.close()


def test_node_table_when_cells_are_edited_then_refresh_keeps_them(nodes):
    window = nodes.window
    assert not window.revert.isVisible(), "nothing to revert yet"
    window.node_table.item(0, 3).setText("99")
    window.refresh_button.click()
    assert nodes.cell() == "99" and nodes.reads == 1, "Refresh does not drop edits"
    assert "revert" in value(window.status, "text")
    assert window.revert.isVisible()
    window.revert.click()
    assert nodes.cell() == "10.0" and not window.revert.isVisible()
    window.refresh_button.click()
    assert nodes.reads == 3, "Refresh reads again when nothing is edited"


# Checks that the older tests of these windows had.
def test_sidebearing_marker_when_loaded_then_help_and_title_are_right():
    script = load("Reports/Sidebearing Direction Marker")
    assert script["TITLE"] == "Sidebearing Direction Marker"
    assert "foreground" in script["__doc__"].lower() and "Close" in script["__doc__"]
