# this_file: tests/test_demo_window.py
"""The real ``qt_demos.launch`` with App's real Fly layout over offscreen Qt widgets.

PySide6 stands in for PythonQt in this process only; FontLab itself is checked separately.
"""

import ast
import importlib
import sys
from pathlib import Path
from types import ModuleType
from types import SimpleNamespace as NS

import pytest

pytest.importorskip("PySide6")
from PySide6 import QtCore, QtGui, QtWidgets

ROOT = Path(__file__).resolve().parents[1]
OWN = ("PythonQt", "fly", "fontlabapp", "fontlab_python_lessons")


def _ours(name):
    return name.split(".")[0] in OWN


@pytest.fixture
def lessons(monkeypatch):
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
    kept = {name: module for name, module in sys.modules.items() if _ours(name)}
    for name in kept:
        del sys.modules[name]
    gui = NS(**{n: getattr(m, n) for m in (QtGui, QtWidgets) for n in dir(m) if n[0] == "Q"})
    for name in ("QStringListModel", "QAbstractTableModel", "QItemSelectionModel"):
        setattr(gui, name, getattr(QtCore, name))
    binding = ModuleType("PythonQt")
    binding.QtCore, binding.QtGui = QtCore, gui
    binding.private = NS(QObject=QtCore.QObject)
    sys.modules["PythonQt"] = binding
    monkeypatch.setattr(sys, "_fontlab_samples", {}, raising=False)
    demos = importlib.import_module("fontlab_python_lessons.qt_demos")
    windows = importlib.import_module("fontlabapp.fontui.fly_windows")
    scripting = importlib.import_module("fontlabapp.core.scripting")
    monkeypatch.setattr(windows, "_main_window", lambda: None)
    native = NS(MainWindow=lambda: None)
    real = scripting._native
    monkeypatch.setattr(
        scripting, "_native", lambda name: native if name == "fontlab" else real(name)
    )

    def connect_old(self, obj, signature, slot):
        signal = getattr(obj, signature.split("(")[0])
        signal.connect(slot)
        self.connections.append((signal, None, slot))

    monkeypatch.setattr(demos.ExampleHandle, "connect_old", connect_old)
    yield NS(demos=demos, gui=gui, registry=sys._fontlab_samples)
    for window in list(sys._fontlab_samples.values()):
        window.handle.controls.pop("can_close", None)
        window.close()
    app.sendPostedEvents(None, QtCore.QEvent.DeferredDelete)
    app.processEvents()
    for name in [name for name in sys.modules if _ours(name)]:
        del sys.modules[name]
    sys.modules.update(kept)


def builder(lessons, extra=None, **layout):
    """A demo with a picture, two controls, two buttons, a message and Quit."""

    def build(qt):
        """Show a square.

        This paragraph is not for the window.
        """
        handle = lessons.demos.ExampleHandle(qt.QtGui.QWidget(), dict)
        column = qt.QtGui.QVBoxLayout(handle.widget)
        parts = {
            "face": qt.QtGui.QLabel("picture"),
            "size": qt.QtGui.QSpinBox(),
            "name": qt.QtGui.QLineEdit(),
            "Turn": qt.QtGui.QPushButton("Turn"),
            "Save": qt.QtGui.QPushButton("Save"),
            "note": qt.QtGui.QLabel("Nothing yet"),
            "quit": qt.QtGui.QPushButton("Quit"),
        }
        for part in parts.values():
            column.addWidget(part)
        handle.controls.update(parts)
        handle.connect_old(parts["quit"], "clicked()", lambda *args: handle.close())
        if extra is not None:
            extra(handle)
        return handle

    return lessons.demos.fly_layout(**layout)(build) if layout else build


FULL = {
    "picture": "face",
    "message": "note",
    "actions": ("Save", "Turn"),
    "primary": "Turn",
    "rows": (("size", "name"),),
    "captions": {"size": "Size"},
    "help": {"size": "How large the square is."},
}


def test_launch_when_no_layout_is_named_then_content_summary_and_close(lessons):
    window = lessons.demos.launch(builder(lessons), "plain", "A Demo")
    texts = [label.text() for label in window.findChildren(QtWidgets.QLabel)]
    assert window.windowTitle() == "A Demo" and "Show a square." in texts
    assert window.isVisible() and window.fly.preview is None
    assert window.handle.controls["quit"].isHidden(), "The action bar has Close"
    assert lessons.registry["plain"] is window
    window.fly.close_button.click()
    assert window.handle.owner.closed and window.fly.closed


def test_launch_when_layout_is_named_then_each_part_is_in_its_place(lessons):
    window = lessons.demos.launch(builder(lessons, **FULL), "full", "A Demo")
    fly, parts = window.fly, window.handle.controls
    assert fly.preview is parts["face"] and fly.preview_box.isAncestorOf(parts["face"])
    assert fly.status is parts["note"]
    bar = [fly.action_bar.indexOf(parts[key]) for key in ("Save", "Turn")]
    assert 0 <= bar[0] < bar[1]
    blue = [b for b in window.findChildren(QtWidgets.QPushButton) if b.isDefault()]
    assert blue == [parts["Turn"]]
    assert abs(parts["size"].geometry().center().y() - parts["name"].geometry().center().y()) < 4
    captions = [label for label in window.findChildren(QtWidgets.QLabel) if label.text() == "Size"]
    assert [label.buddy() for label in captions] == [parts["size"]]
    assert "How large the square is." in parts["size"].statusTip()
    assert "Show a square." in parts["name"].statusTip(), "Other controls say what the demo is"


def test_layout_when_key_is_unknown_then_error_and_the_handle_is_released(lessons):
    made = []
    with pytest.raises(KeyError, match="no control named 'nose'"):
        lessons.demos.launch(builder(lessons, made.append, picture="nose"), "bad", "A Demo")
    assert made[0].owner.closed and "bad" not in lessons.registry


def test_close_when_demo_refuses_then_window_stays_and_says_why(lessons):
    allowed = []
    build = builder(lessons, lambda h: h.controls.update(can_close=lambda: bool(allowed)))
    window = lessons.demos.launch(build, "veto", "A Demo")
    assert not window.close() and window.isVisible()
    assert not window.handle.owner.closed and not window.fly.closed
    assert "Save or discard" in window.fly.status.text()
    assert lessons.demos.launch(build, "veto", "A Demo") is window, "Unsaved work is kept"
    allowed.append(True)
    assert window.close() and window.handle.owner.closed


def test_launch_when_demo_is_open_then_a_new_window_replaces_it(lessons):
    build = builder(lessons, **FULL)
    first = lessons.demos.launch(build, "again", "A Demo")
    second = lessons.demos.launch(build, "again", "A Demo")
    assert second is not first and first.handle.owner.closed and not second.handle.owner.closed


def test_close_when_button_inside_the_demo_closes_it_then_window_goes_too(lessons):
    window = lessons.demos.launch(builder(lessons), "inner", "A Demo")
    window.handle.controls["quit"].click()
    assert window.handle.owner.closed and not window.isVisible() and window.fly.closed


def test_say_when_demo_reports_then_text_is_in_the_action_bar(lessons):
    window = lessons.demos.launch(builder(lessons), "say", "A Demo")
    window.handle.say("Saved.")
    assert window.fly.status.text() == "Saved."


def test_launch_when_demo_is_frameless_then_the_window_stays_bare(lessons):
    window = lessons.demos.launch(
        builder(lessons, lambda h: h.widget.setWindowFlags(QtCore.Qt.FramelessWindowHint)),
        "bare",
        "A Demo",
    )
    assert window.fly is None and window.windowFlags() & QtCore.Qt.FramelessWindowHint
    assert window.close() and window.handle.owner.closed


def scene(handle, drag=False):
    view = QtWidgets.QGraphicsView(QtWidgets.QGraphicsScene(0, 0, 2000, 1000, handle.widget))
    if drag:
        view.setDragMode(QtWidgets.QGraphicsView.ScrollHandDrag)
    handle.widget.layout().addWidget(view)
    handle.controls["view"] = view


def test_picture_when_scene_is_large_then_fits_until_the_user_zooms(lessons):
    window = lessons.demos.launch(builder(lessons, scene, picture="view"), "scene", "A Demo")
    view = window.picture
    fitted = view.transform().m11()
    assert 0 < fitted < 1, "The whole scene is visible"
    window.resize(window.width() * 2, window.height() * 2)
    assert view.transform().m11() > fitted
    view.scale(3, 3)
    zoomed = view.transform().m11()
    window.resize(window.width() - 200, window.height() - 200)
    assert view.transform().m11() == zoomed


def test_picture_when_scene_can_be_dragged_then_is_not_scaled(lessons):
    build = builder(lessons, lambda handle: scene(handle, drag=True), picture="view")
    assert lessons.demos.launch(build, "drag", "A Demo").picture.transform().m11() == 1


def test_main_window_when_help_moves_over_it_then_its_status_bar_keeps_its_text(lessons):
    def build(qt):
        """Edit a text."""
        return lessons.demos.ExampleHandle(qt.QtGui.QMainWindow(), dict)

    window = lessons.demos.launch(build, "main", "A Demo")
    bar = window.handle.widget.statusBar()
    bar.showMessage("Ready")
    event = QtGui.QStatusTipEvent("**Editor** help")
    QtWidgets.QApplication.sendEvent(window.handle.widget, event)
    assert bar.currentMessage() == "Ready"


def _launched():
    for path in sorted((ROOT / "Scripts").rglob("*.py")):
        source = path.read_text(encoding="utf-8")
        if "fly_layout" in source or "S.launch(" in source:
            yield path, ast.parse(source)


def test_scripts_when_launched_then_their_first_line_can_be_shown():
    long = []
    for path, tree in _launched():
        text = " ".join(ast.get_docstring(tree).split("\n\n")[0].split())
        if not 10 < len(text) <= 120 or not text.endswith("."):
            long.append((path.name, text))
    assert long == []
