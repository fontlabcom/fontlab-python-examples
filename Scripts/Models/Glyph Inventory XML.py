# this_file: Scripts/Models/Glyph Inventory XML.py
# SPDX-License-Identifier: Apache-2.0
"""What: Export the current font's glyph names, Unicode values and revision dates.
How: Read the App glyph catalogue and build XML elements with the standard
library. Escape names and refuse characters that XML cannot represent.
Why: Explicit elements retain every Unicode assignment for later scripts.
Usage: Open a font and Refresh. Inspect the rows, then Copy Report or Export New.
Benefit: Feed a small glyph inventory to a scripting or comparison pipeline.
Requires: FontLab 9, Python 3.11, Fly and App glyph_catalog, draft_signals and
qt_properties. Export requires a new absolute path and never overwrites a file.

Independent rewrite of the Qt simpledommodel example idea. Based on the author's own FontLab sample,
Apache-2.0.
Historical source: rescued/part2/ports/itemviews/pyqt-official/simpledommodel-a59dae9770bfbefb.py
SHA256: c17809b93a3fff1601c20e15f233edbf687f023430e86bf1986772e38bf712d6
Historical source: rescued/part3/pyqt-official-ports/ports/itemviews/pyqt-official/simpledommodel-a59dae9770bfbefb.py
SHA256: 50abde2890c2ca53384733ee94f77b54e3b4b7783efba2a965fc8b68a9becb42
"""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path
from typing import Any

Rows = tuple[tuple[str, ...], ...]
_PANELS: list[Any] = []


def checked(text: str) -> str:
    """Refuse characters which PythonQt can replace during text conversion."""
    for char, name in (
        ("\0", "NUL"),
        ("\r", "CR"),
        ("\u00a0", "NBSP; replace with a normal space"),
        ("\u2028", "line separator"),
        ("\u2029", "paragraph separator"),
    ):
        if char in text:
            raise ValueError(f"Refuse {name} in text.")
    text.encode("utf-8")
    return text


TITLE = "Glyph Inventory XML"
HEADERS = ("Glyph name", "Unicode", "Modified")
HELP = "Open a font and Refresh. Inspect the rows, then Copy Report or Export New."


def build_rows(rows: Rows) -> Rows:
    """Show the three source columns before XML serialization."""
    return rows


def report(rows: Rows) -> str:
    """Build an escaped XML inventory with one element per glyph and scalar."""
    from xml.etree.ElementTree import Element, SubElement, tostring

    for row in rows:
        for text in row:
            if any(
                ord(char) < 32 and char not in "\t\n" or ord(char) in (0xFFFE, 0xFFFF)
                for char in text
            ):
                raise ValueError("Metadata contains an invalid XML character.")
    root = Element("glyph-inventory")
    for name, unicodes, modified in rows:
        glyph = SubElement(root, "glyph", name=name, modified=modified)
        for token in unicodes.split():
            SubElement(glyph, "unicode").text = token
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        + tostring(root, encoding="unicode")
        + "\n"
    )


def show(qt: Any, parent: Any = None, capture: Callable[[], Any] | None = None) -> Any:
    """Open the retained inventory window; ``parent`` stays for the signature."""
    from fontlab_python_lessons.script_window import show_window
    from fly.ap.qt.properties import value
    from fly.ap.ui import FlyWidget, set_help

    if capture is None:
        import fly.ap.glyphs.catalog.model as catalogue

        capture = catalogue.capture
    gui = qt.QtGui

    class Panel(FlyWidget):
        """The glyph rows, the XML report and its export."""

        big = True

        def build(self) -> None:
            page = self.add_page("Inventory")
            self.snapshot: Rows = ()
            self.captured = False
            self.model = gui.QStandardItemModel(page.widget)
            self.model.setHorizontalHeaderLabels(list(HEADERS))
            self.table_view = gui.QTableView(page.widget)
            self.table_view.setModel(self.model)
            self.table_view.horizontalHeader().setStretchLastSection(True)
            set_help(self.table_view, "Glyphs", HELP)
            page.process.addWidget(self.table_view, 1)
            self.export_field = page.add_row(
                page.process,
                "New report file",
                gui.QLineEdit(page.widget),
                "An absolute path to a file that does not exist yet.",
                stretch=True,
            )
            buttons = [
                self.button("Copy Report", self.copy_report, "Copies the XML report."),
                self.button("Export New", self.export_report, "Writes the XML report to the new file."),
            ]
            self.set_actions(page, refresh=self.refresh, more=buttons, primary=buttons[-1])
            self.perform(self.refresh)

        def button(self, label: str, action: Any, text: str) -> Any:
            """One button for the action bar."""
            button = gui.QPushButton(label, self.widget)
            set_help(button, label, text)
            self.connect(button.clicked, lambda *args: self.perform(action))
            return button

        def perform(self, action: Any) -> None:
            try:
                action()
            except (ValueError, RuntimeError, TimeoutError, UnicodeError, OSError) as error:
                self.set_status(str(error))

        def refresh(self) -> None:
            """Publish the new rows only after all of them passed the text check."""
            rows = tuple(
                tuple(checked(cell) for cell in row) for row in capture().rows
            )
            table = [[checked(text) for text in row] for row in build_rows(rows)]
            self.model.setRowCount(0)
            for row in table:
                cells = [gui.QStandardItem(text) for text in row]
                for item in cells:
                    item.setEditable(False)
                self.model.appendRow(cells)
            self.snapshot, self.captured = rows, True
            self.set_status(f"Captured {len(rows)} glyphs.")

        def copy_report(self) -> None:
            if not self.captured:
                raise ValueError("Refresh first.")
            gui.QApplication.clipboard().setText(checked(report(self.snapshot)))
            self.set_status("Report copied.")

        def export_report(self) -> None:
            if not self.captured:
                raise ValueError("Refresh first.")
            content = checked(report(self.snapshot))
            path = Path(str(value(self.export_field, "text"))).expanduser()
            if not path.is_absolute():
                raise ValueError("Enter an absolute new report path.")
            with path.open("x", encoding="utf-8", newline="\n") as stream:
                stream.write(content)
            self.set_status("Report exported.")

        def close(self) -> None:
            super().close()
            if self in _PANELS:
                _PANELS.remove(self)

    panel = Panel(TITLE, package=lambda: True)  # the script checks the font itself
    _PANELS.append(panel)
    show_window(panel)
    return panel


def main() -> None:
    """Use FontLab's application, main window and lazy Fly namespaces."""
    from fly import fl, qt

    show(qt, fl.MainWindow())


if __name__ == "__main__":
    main()
