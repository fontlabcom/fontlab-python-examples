# this_file: lessons/candidate_tests/models_candidate/test_widgets.py
"""Actual offscreen Qt widgets behind a PythonQt-shaped, host-free boundary.

PySide6 is used in this isolated test process only. Production imports PythonQt
through fly.qt and shares App's real NamesDialog/connection/close implementation.
These tests do not establish native FontLab acceptance.
"""

import importlib
import importlib.util
import os
import sys
from pathlib import Path
from types import ModuleType
from types import SimpleNamespace as NS

import pytest
from PySide6 import QtCore, QtGui, QtTest, QtUiTools, QtWidgets
from test_domain import Source

ROOT = Path(__file__).resolve().parents[2]
WORKSPACE = ROOT.parents[1]


class Properties:
    """Expose the PythonQt property shape while running actual Qt widgets."""

    def __getattribute__(self, name):
        value = super().__getattribute__(name)
        if name in {"palette", "font", "text", "value", "currentText"} and callable(value):
            return value()
        return value


@pytest.fixture(scope="session")
def application():
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
    yield app


@pytest.fixture
def host(monkeypatch, application):
    gui = NS(**{name: getattr(QtGui, name) for name in dir(QtGui) if name.startswith("Q")})
    for name in dir(QtWidgets):
        if name.startswith("Q"):
            value = getattr(QtWidgets, name)
            setattr(
                gui,
                name,
                type(name, (Properties, value), {})
                if isinstance(value, type) and issubclass(value, QtWidgets.QWidget)
                else value,
            )
    gui.QStringListModel = QtCore.QStringListModel
    gui.QAbstractTableModel = QtCore.QAbstractTableModel
    gui.QWidget = QtWidgets.QWidget

    class Loader(QtUiTools.QUiLoader):
        def createWidget(self, classname, parent=None, name=""):
            widget = getattr(gui, classname)(parent)
            widget.setObjectName(name)
            return widget

    qt = NS(QtCore=QtCore, QtGui=gui, QtUiTools=NS(QUiLoader=Loader))
    source = Source()
    source.calls = []
    source.select_glyphs = lambda names, **kw: source.calls.append((names, kw)) or names
    native = NS(MainWindow=lambda: None)
    parent_module = ModuleType("fontlabapp")
    parent_module.__path__ = [
        os.environ.get("EXAMPLES_APP_SOURCE", str(WORKSPACE / "fontlab-fontlabapp/src/fontlabapp"))
    ]
    parent_module._native = lambda name: qt if name == "PythonQt" else native
    monkeypatch.setitem(sys.modules, "fontlabapp", parent_module)
    for name in ("fontlabapp.core.scripting", "fontlabapp.glyphs.names.ui"):
        monkeypatch.delitem(sys.modules, name, raising=False)
    scripting = importlib.import_module("fontlabapp.core.scripting")
    for name in (
        "current_package",
        "names_font_glyphs",
        "names_font_window_selection",
        "inspectors_api",
        "select_glyphs",
    ):
        monkeypatch.setattr(scripting, name, getattr(source, name))
    fly = ModuleType("fly")
    fly.__path__ = []
    fly.qt = qt
    ap = ModuleType("fly.ap")
    ap.__path__ = []
    core = ModuleType("fly.ap.core")
    core.__path__ = []
    core.scripting = scripting
    ap.core = core
    fly.ap = ap
    monkeypatch.setitem(sys.modules, "fly", fly)
    monkeypatch.setitem(sys.modules, "fly.ap", ap)
    monkeypatch.setitem(sys.modules, "fly.ap.core", core)
    monkeypatch.setitem(sys.modules, "fly.ap.core.scripting", scripting)
    # The real Fly layout of App, over the same widgets; only the preview is a stand-in.
    binding = ModuleType("PythonQt")
    binding.QtCore, binding.QtGui = QtCore, gui
    monkeypatch.setitem(sys.modules, "PythonQt", binding)
    before = set(sys.modules)
    layout = importlib.import_module("fontlabapp.fontui.fly")
    windows = importlib.import_module("fontlabapp.fontui.fly_windows")
    hosting = importlib.import_module("fontlabapp.fontui.hosting")
    help_module = importlib.import_module("fontlabapp.qt.help")
    monkeypatch.setattr(windows, "_main_window", lambda: None)
    host_font = NS(current=None)
    monkeypatch.setattr(layout.FlyWidget, "font", property(lambda self: host_font.current))
    previews = []

    class Preview(layout.Owned):
        """Record what the lesson asks of its TText."""

        def __init__(self, font, parent, mode):
            super().__init__(parent)
            self.font, self.mode, self.shown, self.layer = font, mode, None, None
            self.cell, self.gone = None, False
            previews.append(self)

        def set_layer(self, layer):
            self.layer = layer

        def set_text(self, text):
            self.shown = text

        def load(self, name, layer):
            self.shown, self.layer = name, layer

        def highlight_cell(self, row):
            self.cell = row

        def close(self):
            self.gone = True
            super().close()

    ui = ModuleType("fly.ap.ui")
    ui.FlyWidget, ui.TText = layout.FlyWidget, Preview
    fontui = ModuleType("fly.ap.fontui")
    fontui.__path__ = []
    fontui.hosting = hosting
    ap_qt = ModuleType("fly.ap.qt")
    ap_qt.__path__ = []
    for name, module in (
        ("fly.ap.ui", ui),
        ("fly.ap.fontui", fontui),
        ("fly.ap.fontui.hosting", hosting),
        ("fly.ap.qt", ap_qt),
        ("fly.ap.qt.help", help_module),
    ):
        monkeypatch.setitem(sys.modules, name, module)
    for name in list(sys.modules):
        if name.startswith("fontlab_python_lessons.") and name.rsplit(".", 1)[-1] in {
            "_dialog",
            "panels",
            "form_dialog",
            "ui",
        }:
            monkeypatch.delitem(sys.modules, name)
    dialogs = []

    def make(name):
        from fontlab_python_lessons import launch

        dialog = launch(name)
        dialogs.append(dialog)
        return dialog

    yield NS(
        qt=qt,
        source=source,
        make=make,
        scripting=scripting,
        dialogs=dialogs,
        font=host_font,
        previews=previews,
    )
    for dialog in dialogs:
        try:
            dialog.close()
        except RuntimeError:
            pass
    QtCore.QCoreApplication.sendPostedEvents(None, QtCore.QEvent.DeferredDelete)
    application.processEvents()
    for name in ("fontlabapp.core.scripting", "fontlabapp.glyphs.names.ui"):
        sys.modules.pop(name, None)
    for name in set(sys.modules) - before:
        if name.startswith("fontlabapp."):
            del sys.modules[name]


def test_name_filter_when_prefix_select_and_refresh_then_uses_real_ordered_names(host):
    dialog = host.make("glyph-name-filter")
    assert dialog.model.stringList() == host.source.names
    dialog.query.setText("a")
    dialog.filter_button.click()
    assert dialog.model.stringList() == ["A", "Aacute"]
    index = dialog.model.index(1, 0)
    dialog.view.selectionModel().select(index, QtCore.QItemSelectionModel.Select)
    dialog.select_button.click()
    assert host.source.calls == [(["Aacute"], {"package_id": 14})]
    host.source.names.append("a.new")
    dialog.filter_button.click()
    assert dialog.snapshot is None and not dialog.select_button.isEnabled()
    assert "Refresh" in dialog.status.text
    dialog.refresh_button.click()
    assert dialog.model.stringList() == ["A", "Aacute", "a.new"]


def test_filter_when_return_is_pressed_then_filters_and_never_selects(host):
    dialog = host.make("glyph-name-filter")
    dialog.query.setText("a")
    QtTest.QTest.keyClick(dialog.query, QtCore.Qt.Key_Return)
    assert dialog.model.stringList() == ["A", "Aacute"], "Return applies the prefix"
    assert host.source.calls == [] and dialog.snapshot is not None
    index = dialog.model.index(1, 0)
    dialog.view.selectionModel().select(index, QtCore.QItemSelectionModel.Select)
    QtTest.QTest.keyClick(dialog.view, QtCore.Qt.Key_Return)
    assert host.source.calls == [], "Return never changes the selection in the Font window"


def test_filter_when_no_rows_selected_or_no_matches_then_no_selection_write(host):
    dialog = host.make("glyph-name-filter")
    dialog.select_button.click()
    assert host.source.calls == [] and dialog.snapshot is None
    dialog.refresh_button.click()
    dialog.query.setText("does-not-exist")
    dialog.filter_button.click()
    assert dialog.model.rowCount() == 0 and not dialog.select_button.isEnabled()


def test_metrics_when_real_rows_then_actual_qt_model_preserves_zero_missing_and_roles(host):
    from fontlab_python_lessons.domain import Metric
    from fontlab_python_lessons.models import metrics_model

    dialog = host.make("glyph-metrics-model")
    model = dialog.model
    assert model.rowCount() == 2 and model.columnCount() == 3
    assert model.data(model.index(1, 1)) == 0
    assert model.data(model.index(0, 2)) == 0
    assert model.headerData(1, QtCore.Qt.Horizontal) == "Advance"
    assert model.headerData(-1, QtCore.Qt.Horizontal) is None
    assert model.headerData(0, QtCore.Qt.Vertical) is None
    assert model.rowCount(model.index(0, 0)) == model.columnCount(model.index(0, 0)) == 0
    assert model.data(QtCore.QModelIndex()) is None
    assert model.data(model.index(0, 0), QtCore.Qt.ToolTipRole) is None
    assert model.data(model.index(0, 1), QtCore.Qt.TextAlignmentRole)
    assert not model.flags(model.index(0, 0)) & QtCore.Qt.ItemIsEditable
    assert model.flags(QtCore.QModelIndex()) == QtCore.Qt.NoItemFlags
    other = metrics_model(host.qt, (Metric("missing", None, None),), dialog)
    assert other.data(other.index(0, 1)) == "—"
    host.source.selected = []
    dialog.refresh_button.click()
    assert dialog.model.rowCount() == 0 and "0 selected" in dialog.status.text


def test_form_when_preview_then_loads_actual_resource_and_never_writes_font(host):
    dialog = host.make("glyph-metrics-form")
    assert dialog.snapshot is not None, dialog.status.text
    assert dialog.glyph_name.currentText == "A"
    assert dialog.actual_advance.text == "600" and dialog.actual_lsb.text == "0"
    dialog.advance_box.setValue(612.5)
    dialog.preview_button.click()
    assert "change +12.5" in dialog.result_label.text
    assert host.source.rows["A"] == (600, 0) and host.source.calls == []
    dialog.glyph_name.setCurrentIndex(3)
    assert dialog.actual_advance.text == "0" and dialog.actual_lsb.text == "0"
    host.source.rows["zero"] = (1, 0)
    dialog.preview_button.click()
    assert dialog.snapshot is None and not dialog.preview_button.isEnabled()
    assert dialog.result_label.text == ""
    dialog.refresh_button.click()
    assert dialog.snapshot is not None


@pytest.mark.parametrize("name", ["glyph-name-filter", "glyph-metrics-model", "glyph-metrics-form"])
def test_panel_when_no_font_and_read_failure_then_close_remains_connected(host, name):
    host.source.package = None
    dialog = host.make(name)
    assert dialog.snapshot is None and "Open a font" in dialog.status.text
    assert dialog.close_button.isEnabled()
    assert dialog._connections, "Close must remain owned and connected"
    dialog.close_button.click()
    assert dialog._connections == [], "App must disconnect every owned signal"


@pytest.mark.parametrize("name", ["glyph-name-filter", "glyph-metrics-model", "glyph-metrics-form"])
def test_panel_when_relaunch_then_replaces_only_owned_dialog_and_cleans_slots(host, name):
    first = host.make(name)
    second = host.make(name)
    assert first is not second and first._connections == []
    second.close()
    assert second.snapshot is None and second._connections == []


def test_form_when_missing_resource_or_controls_then_remains_closable(host, monkeypatch):
    from fontlab_python_lessons import forms

    monkeypatch.setattr(forms, "files", lambda package: Path("/nonexistent-owned-resource"))
    dialog = host.make("glyph-metrics-form")
    assert dialog.snapshot is None and "Cannot open" in dialog.status.text
    assert dialog.close_button.isEnabled()


def test_form_when_empty_font_then_has_no_invented_values_or_preview(host):
    host.source.names = host.source.selected = []
    dialog = host.make("glyph-metrics-form")
    assert dialog.snapshot is not None and dialog.snapshot.rows == ()
    assert dialog.actual_advance.text == "—" and not dialog.preview_button.isEnabled()


def test_capture_when_read_raises_then_clears_previously_displayed_models(host, monkeypatch):
    dialog = host.make("glyph-metrics-model")

    def fail():
        raise RuntimeError("owned read failure")

    monkeypatch.setattr(host.scripting, "names_font_glyphs", fail)
    dialog.refresh_button.click()
    assert dialog.snapshot is None and dialog.model is None
    assert "owned read failure" in dialog.status.text


def test_form_when_required_control_absent_then_deletes_partial_form_and_keeps_close(
    host, monkeypatch
):
    from fontlab_python_lessons import forms

    monkeypatch.setattr(forms, "CONTROL_NAMES", forms.CONTROL_NAMES + ("missingOwnedControl",))
    dialog = host.make("glyph-metrics-form")
    assert dialog.snapshot is None and "lacks required controls" in dialog.status.text
    assert dialog.close_button.isEnabled()


def test_actual_app_layout_when_empty_falsey_glyph_then_reads_its_zero_metrics(host, monkeypatch):
    from fontlab_python_lessons.domain import capture

    inspectors = importlib.import_module("fontlabapp.proof.inspectors.model")

    class Glyph:
        def __bool__(self):
            return False

        def findLayer(self, name):
            return NS(
                isNull=False,
                advanceWidth=0,
                boundingBox=NS(width=lambda: 100, height=lambda: 100, x=lambda: 0),
            )

    host.source.package.findName = lambda name: Glyph()
    monkeypatch.setattr(host.scripting, "inspectors_api", lambda: inspectors)
    scanned = capture(host.scripting, "metrics")
    assert [(r.advance, r.lsb) for r in scanned.rows] == [(0, 0), (0, 0)]


def test_form_when_wrong_control_type_then_rejects_resource_and_releases_form(
    host, monkeypatch, tmp_path
):
    from fontlab_python_lessons import forms

    resource = ROOT / "src/fontlab_python_lessons/resources/glyph-metrics-form.ui"
    altered = tmp_path / "resources"
    altered.mkdir()
    (altered / resource.name).write_text(
        resource.read_text().replace(
            'class="QDoubleSpinBox" name="advanceBox"', 'class="QLabel" name="advanceBox"'
        )
    )
    monkeypatch.setattr(forms, "files", lambda package: tmp_path)
    dialog = host.make("glyph-metrics-form")
    assert dialog.snapshot is None and "wrong control type" in dialog.status.text
    assert dialog.close_button.isEnabled(), "Invalid resources must retain a working Close"


def test_form_when_corrupt_resource_then_close_remains_usable(host, monkeypatch, tmp_path):
    from fontlab_python_lessons import forms

    resources = tmp_path / "resources"
    resources.mkdir()
    (resources / "glyph-metrics-form.ui").write_text("<ui><broken")
    monkeypatch.setattr(forms, "files", lambda package: tmp_path)
    dialog = host.make("glyph-metrics-form")
    assert dialog.snapshot is None and dialog.status.text
    dialog.close_button.click()
    assert dialog._connections == [], "Corrupt resources must release owned signals"


def test_launch_when_unknown_name_then_refuses_before_native_import():
    from fontlab_python_lessons import launch

    with pytest.raises(ValueError, match="Unknown lesson"):
        launch("unknown")


def _inside(part):
    """The list of a combo box and the field of a number box are not controls of their own."""
    owner = part.parent()
    while owner is not None and not isinstance(
        owner, (QtWidgets.QComboBox, QtWidgets.QAbstractSpinBox)
    ):
        owner = owner.parent()
    return owner is not None


@pytest.mark.parametrize(
    ("name", "main"),
    [
        ("glyph-name-filter", "Apply Prefix"),
        ("glyph-metrics-model", "Refresh"),
        ("glyph-metrics-form", "Preview Difference"),
    ],
)
def test_lesson_when_open_then_bar_has_one_main_button_and_every_control_has_help(host, name, main):
    dialog = host.make(name)
    buttons = dialog.findChildren(QtWidgets.QPushButton)
    assert [b.text for b in buttons if b.isDefault()] == [main]
    assert dialog.close_button.isVisible() and dialog.refresh_button.isVisible()
    kinds = ("QPushButton", "QLineEdit", "QComboBox", "QDoubleSpinBox", "QListView", "QTableView")
    parts = [part for kind in kinds for part in dialog.findChildren(getattr(QtWidgets, kind))]
    silent = [part for part in parts if not part.statusTip() and not _inside(part)]
    assert silent == []
    assert dialog._connections, "The open lesson owns its signals"
    dialog.close()
    assert dialog._connections == [] and dialog.fly.closed


def test_preview_when_no_font_then_stays_hidden(host):
    dialog = host.make("glyph-name-filter")
    assert host.previews == [] and dialog.fly.preview_box.isHidden()


def test_filter_preview_when_filtered_and_row_clicked_then_shows_and_marks_glyphs(host):
    host.font.current = object()
    dialog = host.make("glyph-name-filter")
    preview = host.previews[0]
    dialog.query.setText("a")
    dialog.filter_button.click()
    assert (preview.mode, preview.shown) == ("text", "/A/Aacute")
    assert preview.layer == dialog.snapshot.master and not dialog.fly.preview_box.isHidden()
    dialog.view.clicked.emit(dialog.model.index(1, 0))
    assert preview.cell == 1


def test_form_preview_when_glyph_chosen_then_shows_that_glyph(host):
    host.font.current = object()
    dialog = host.make("glyph-metrics-form")
    dialog.glyph_name.setCurrentIndex(1)
    assert host.previews[0].mode == "glyph"
    assert host.previews[0].shown == host.source.names[1]


def test_preview_when_font_closed_or_changed_then_replaced(host):
    host.font.current = object()
    dialog = host.make("glyph-metrics-model")
    dialog.refresh_button.click()
    assert len(host.previews) == 1, "The same font keeps its preview"
    host.font.current = None
    dialog.refresh_button.click()
    assert host.previews[0].gone and dialog.fly.preview_box.isHidden()
    host.font.current = object()
    dialog.refresh_button.click()
    assert len(host.previews) == 2 and dialog.fly.preview is host.previews[1]


def test_launch_when_lesson_is_open_then_replaces_it_and_places_each_once(host):
    first = host.make("glyph-name-filter")
    second = host.make("glyph-name-filter")
    assert first is not second and first.fly.closed
    second.resize(900, 700)
    second.fit()
    assert second.width() == 900, "A window on screen keeps the user's size"
