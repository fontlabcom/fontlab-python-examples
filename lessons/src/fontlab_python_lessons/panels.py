# this_file: lessons/src/fontlab_python_lessons/panels.py
# SPDX-License-Identifier: Apache-2.0
"""Teach native list/table models using real current-font data and safe actions."""

from typing import Any

from fly import qt
import fly.ap.core.scripting as api
from fly.ap.qt.help import set_help

from ._dialog import LessonDialog
from .domain import capture, ensure_current, filtered
from .models import metrics_model


class GlyphNameFilter(LessonDialog):
    """Filter a font's actual names and select explicitly chosen result rows."""

    def __init__(self, parent: Any = None) -> None:
        LessonDialog.__init__(self, parent, "Glyph Name Filter", "glyph-name-filter")
        self.subtitle.setText(
            "Find glyphs by the start of their name and select them in the Font window."
        )
        self.start(self.build)

    def build(self) -> None:
        """Create the native list view and explicit filter/select controls."""
        self.query = qt.QtGui.QLineEdit()
        self.query.setPlaceholderText("First letters of the name")
        self.filter_button = qt.QtGui.QPushButton("Apply Prefix")
        self.select_button = qt.QtGui.QPushButton("Select Chosen Rows")
        self.view = qt.QtGui.QListView()
        self.view.setSelectionMode(qt.QtGui.QAbstractItemView.ExtendedSelection)
        self.view.setEditTriggers(qt.QtGui.QAbstractItemView.NoEditTriggers)
        set_help(self.query, "Starts with", "The first letters of the glyph names. Empty shows all glyphs.")
        set_help(self.filter_button, "Apply Prefix", "Shows only the names that start with these letters.")
        set_help(self.view, "Glyph names", "Choose one or more names. Shift or Cmd adds to the choice.")
        set_help(
            self.select_button,
            "Select Chosen Rows",
            "Selects these glyphs in the Font window. The font stays as it is.",
        )
        row = qt.QtGui.QHBoxLayout()
        row.addWidget(qt.QtGui.QLabel("Starts with"))
        row.addWidget(self.query, 1)
        row.addWidget(self.filter_button)
        self.content.addLayout(row)
        self.content.addWidget(self.view, 1)
        # Return in the field filters; it must never change the selection.
        self.set_actions(self.select_button, primary=self.filter_button)
        self._connect(self.view.clicked, lambda index, *args: self.highlight(index.row()))
        self._connect(self.filter_button.clicked, lambda *args: self.apply_filter())
        self._connect(self.select_button.clicked, lambda *args: self.select())

    def refresh(self) -> None:
        """Adopt current font/master/membership only after a complete read."""
        self.invalidate()
        self.snapshot = capture(api, "names")
        self.filter_button.setEnabled(True)
        self.apply_filter()

    def apply_filter(self) -> None:
        """Reject stale membership before replacing the displayed result list."""
        scanned = self.require_snapshot()
        ensure_current(api, scanned)
        self.visible_names = filtered(scanned.names, str(self.query.text))
        self.set_model(qt.QtGui.QStringListModel(list(self.visible_names), self))
        self.select_button.setEnabled(bool(self.visible_names))
        self.show_glyphs(self.visible_names, scanned.master)
        self.status.setText(
            f"{len(self.visible_names)} of {len(scanned.names)} glyphs · {scanned.master}"
        )

    def select(self) -> None:
        """Select chosen visible rows; refuse stale source before any selection edit."""
        scanned = self.require_snapshot()
        ensure_current(api, scanned)
        rows = {index.row() for index in self.view.selectedIndexes()}
        names = [name for row, name in enumerate(self.visible_names) if row in rows]
        if not names:
            raise ValueError("Choose one or more result rows first.")
        selected = api.select_glyphs(names, package_id=scanned.package_id)
        self.status.setText(f"Selected {len(selected)} glyphs. Font data unchanged.")


class GlyphMetricsModel(LessonDialog):
    """Display exact current-master metrics for the Font window selection."""

    def __init__(self, parent: Any = None) -> None:
        LessonDialog.__init__(self, parent, "Glyph Metrics Model", "glyph-metrics-model")
        self.subtitle.setText(
            "Advance width and left sidebearing of the glyphs selected in the Font window."
        )
        self.start(self.build)

    def build(self) -> None:
        """Create an actual Qt table view; all editing remains disabled."""
        self.view = qt.QtGui.QTableView()
        self.view.setEditTriggers(qt.QtGui.QAbstractItemView.NoEditTriggers)
        self.view.setAlternatingRowColors(True)
        set_help(
            self.view,
            "Metrics",
            "One row for each selected glyph. A dash means that the master has no such layer.",
        )
        self.content.addWidget(self.view, 1)
        self._connect(self.view.clicked, lambda index, *args: self.highlight(index.row()))

    def refresh(self) -> None:
        """Publish measured rows atomically, including empty and zero-width glyphs."""
        self.invalidate()
        scanned = capture(api, "metrics")
        self.set_model(metrics_model(qt, scanned.rows, self))
        self.view.resizeColumnsToContents()
        self.snapshot = scanned
        self.show_glyphs([row.name for row in scanned.rows], scanned.master)
        self.status.setText(
            f"{len(scanned.rows)} selected glyphs · {scanned.master}. Refresh after edits."
        )
