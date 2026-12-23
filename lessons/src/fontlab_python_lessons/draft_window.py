# this_file: lessons/src/fontlab_python_lessons/draft_window.py
# SPDX-License-Identifier: Apache-2.0
"""The Fly window shared by the local text drafts; ``show_draft`` opens it.

What: the script's ``populate(panel, qt)`` adds its own controls to
``panel.stack`` and its buttons with ``panel.button``. This window adds the
export path and the actions Copy, Export New, and Discard and Close.
Why: an unsaved draft must stay open until it is exported or discarded.
"""

from collections.abc import Callable
from typing import Any


def show_draft(qt: Any, title: str, populate: Callable[..., Any], panels: list) -> Any:
    """Open one draft window and keep it in ``panels`` until it closes."""
    from fly.ap.qt.properties import value
    from fly.ap.ui import FlyWidget, set_help

    from .script_window import show_window

    gui = qt.QtGui
    script = populate.__globals__

    class Draft(FlyWidget):
        """A local draft: ``payload`` is what Export New writes."""

        big = True

        def build(self) -> None:
            page = self.add_page("Draft")
            self.page, self.stack = page, page.process
            self.dirty = False
            self.highlighter: Any = None
            self.bar_buttons: list[Any] = []
            self.destination = gui.QLineEdit(page.widget)
            self.set_status("Local draft. Font data stays unchanged.")
            populate(self, qt)
            page.add_row(
                self.stack,
                "New export file",
                self.destination,
                "An absolute path to a file that does not exist yet.",
                stretch=True,
            )
            self.button("Copy", self.copy_text, "Puts the text on the clipboard.")
            self.button(
                "Discard and Close",
                self.discard,
                "Closes the window and drops what you did not export.",
                closing=True,
            )
            export = self.button(
                "Export New", self.save, "Writes the draft to the new file."
            )
            self.set_actions(page, more=self.bar_buttons, primary=export)
            self.dirty = False

        def button(
            self,
            label: str,
            callback: Callable[[], Any],
            help: str,
            row: Any = None,
            *,
            closing: bool = False,
        ) -> Any:
            """A button in ``row``, else in the action bar."""
            button = gui.QPushButton(label, self.widget)
            set_help(button, label, help)
            self.connect(
                button.clicked, lambda *args: self.run(callback), closing=closing
            )
            if row is None:
                self.bar_buttons.append(button)
            else:
                row.addWidget(button)
            return button

        def wire(self, signal: Any, callback: Callable[..., Any]) -> None:
            self.connect(signal, callback)

        def run(self, callback: Callable[[], Any]) -> None:
            try:
                callback()
            except Exception as error:  # noqa: BLE001 - contain native callback/lifecycle failures
                self.set_status(str(error))

        def edited(self, *args: Any) -> None:
            self.dirty = True
            self.set_status(
                "Unsaved draft. Export before closing, or Discard and Close."
            )

        def checked_text(self, content: str) -> str:
            script["check_text"](content)
            if hasattr(self, "editor"):
                script["read_editor_exact"](self.editor, gui)
            return content

        def save(self) -> None:
            content = self.checked_text(self.payload())
            script["export_new"](str(value(self.destination, "text")), content)
            self.dirty = False
            if hasattr(self, "after_save"):
                self.after_save()
            self.set_status("Export saved. Existing files are never overwritten.")

        def copy_text(self) -> None:
            content = getattr(self, "copy_payload", None) or self.payload
            gui.QApplication.clipboard().setText(self.checked_text(content()))
            self.set_status("Text copied.")

        def discard(self) -> None:
            self.dirty = False
            self.close()

        def close(self) -> None:
            if getattr(self, "dirty", False) and not self.destroying:
                self.set_status("Unsaved draft. Export, or use Discard and Close.")
                raise RuntimeError("Unsaved draft. Export, or use Discard and Close.")
            if getattr(self, "highlighter", None) is not None:
                self.highlighter.setDocument(None)
                self.highlighter = None
            super().close()
            if self in panels:
                panels.remove(self)

    panel = Draft(title, package=lambda: True)  # a draft needs no font
    panels.append(panel)
    show_window(panel)
    return panel
