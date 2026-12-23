# this_file: lessons/src/fontlab_python_lessons/_dialog.py
# SPDX-License-Identifier: Apache-2.0
"""Compose lessons on App's existing owned NamesDialog lifecycle.

Build Close/status before reading font data or loading a form. All failure
paths clear borrowed snapshots and actions while leaving the dialog closable.
"""

from collections.abc import Callable
from typing import Any

import fly.ap.core.scripting as api
from fly.ap.fontui.hosting import host_fly, open_fly
from fly.ap.ui import TText

from .domain import Snapshot

PREVIEW_GLYPHS = 100  # more would only make the preview slow
BaseDialog = api.names_dialog_type()


class LessonDialog(BaseDialog):
    """A Fly layout on App's signal ownership, registry and modeless dialog destruction."""

    PREVIEW = "text"  # or "glyph": one large glyph

    def __init__(self, parent: Any, title: str, key: str) -> None:
        BaseDialog.__init__(self, parent, title, "examples-" + key)
        self.snapshot: Snapshot | None = None
        self.model: Any = None
        self.opened = False
        self.preview_id: int | None = None  # the package that the preview shows
        self.setMinimumWidth(0)
        self.fly = host_fly(self, title, self.PREVIEW, big=False)
        self.page = self.fly.add_page(title)
        self.content = self.page.process
        self.root.removeWidget(self.subtitle)
        self.subtitle.setWordWrap(True)
        self.content.addWidget(self.subtitle)
        self.status = self.fly.status
        self.refresh_button = self.fly.refresh_button
        self.close_button = self.fly.close_button
        self.fly.preview_box.hide()
        self.set_actions()

    def set_actions(self, *buttons: Any, primary: Any = "refresh") -> None:
        """Put ``buttons`` of the lesson next to Refresh and Close in the action bar."""
        self.fly.set_actions(
            self.page, refresh=self.refresh_all, more=buttons, primary=primary
        )

    def start(self, build: Callable[[], None]) -> None:
        """Contain build/read faults after Close and status already exist."""
        try:
            build()
            self.refresh_all()
        except Exception as error:  # noqa: BLE001 - contain native UI build/read faults
            self.invalidate()
            self.status.setText(str(error))

    def refresh_all(self) -> None:
        """Read the font again; a failed read leaves no old results behind."""
        try:
            self.follow_font()
            self.refresh()
        except Exception:
            self.invalidate()
            raise

    # --- the preview -------------------------------------------------------------------
    def follow_font(self) -> None:
        """Show the glyphs of the current font; without a font there is no preview."""
        font = self.fly.font
        current = None if font is None else int(api.current_package().id)
        if current == self.preview_id:
            return
        fly = self.fly
        for old in (fly.bar, fly.preview):
            if old is not None:
                old.close()
                fly.children.remove(old)
        fly.bar = fly.preview = None
        self.preview_id = current
        if font is not None:
            fly.set_preview(TText(font, fly.preview_box, mode=self.PREVIEW))
        fly.preview_box.setVisible(font is not None)

    def show_glyphs(self, names: Any, master: str) -> None:
        """Draw ``names`` in ``master``: as one text, or the first name as a glyph."""
        preview = self.fly.preview
        if preview is None:
            return
        if self.PREVIEW == "glyph":
            preview.load(names[0] if names else None, master)
            return
        preview.set_layer(master)
        preview.set_text("".join(f"/{name}" for name in names[:PREVIEW_GLYPHS]))

    def highlight(self, row: int) -> None:
        """Mark the glyph of a result row in the preview."""
        if self.fly.preview is not None and row < PREVIEW_GLYPHS:
            self.fly.preview.highlight_cell(row)

    def fit(self) -> None:
        """First size and place of the shown window; a window on screen keeps its own."""
        if not self.opened:
            self.opened = True
            open_fly(self.fly, self)

    def invalidate(self) -> None:
        """Clear data, disable actions and detach the old model before deletion."""
        self.snapshot = None
        view = getattr(self, "view", None)
        if view is not None:
            view.setModel(None)
        if self.model is not None:
            self.model.deleteLater()
            self.model = None
        self.visible_names = ()
        for name in ("select_button", "filter_button", "preview_button"):
            control = getattr(self, name, None)
            if control is not None:
                control.setEnabled(False)
        for name in ("result_label", "actual_advance", "actual_lsb"):
            control = getattr(self, name, None)
            if control is not None:
                control.setText("")

    def require_snapshot(self) -> Snapshot:
        """Fail before any action when a source read has failed or been cleared."""
        if self.snapshot is None:
            raise ValueError("No current results. Click Refresh.")
        return self.snapshot

    def set_model(self, model: Any) -> None:
        """Replace a parent-owned model and release its obsolete Python reference."""
        previous = self.model
        self.model = model
        self.view.setModel(model)
        if previous is not None:
            previous.deleteLater()

    def closeEvent(self, event: Any) -> None:
        """Discard borrowed data; App disconnects every slot before deletion."""
        self.snapshot = None
        BaseDialog.closeEvent(self, event)
        self.fly.close()

    def refresh(self) -> None:
        """Subclasses replace their complete snapshot and visible data."""
        raise NotImplementedError
