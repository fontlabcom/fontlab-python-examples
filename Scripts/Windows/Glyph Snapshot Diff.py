# this_file: Scripts/Windows/Glyph Snapshot Diff.py
# SPDX-License-Identifier: Apache-2.0
"""What: Compare the first captured glyph catalogue with the newest capture.
How: Bind both snapshots to the current font package. Match glyph names and
compare complete Unicode sets plus modification dates and epoch milliseconds.
Report added, removed, re-encoded and modified glyphs in separate change rows.
Why: A focused difference is easier to review than two complete inventories.
Usage: Run to capture the baseline. Make changes in FontLab, then Capture Latest.
The first capture stays fixed. Reset Baseline explicitly starts a new comparison,
including after switching fonts. Previous and Next page the display; Copy All Diff
copies the complete comparison. Renames appear as a removed and an added glyph.
A glyph can be both re-encoded and modified. Unicode order alone is not a change.
Benefit: Review the actual effects of a script or manual edit, with every changed
Unicode and modification value retained. This tool changes no font data.
Setup: FontLab 9, Python 3.11, Fly and App with glyph_catalog, scripting,
draft_signals. The modeless window contains one reusable table.
Independent rewrite of the Qt mdi example idea (Qt/Nokia, Riverbank).
Based on the author's own FontLab sample, Apache-2.0.
No upstream code or assets copied.

Historical source: rescued/part3/pyqt-official-ports/ports/mainwindows/pyqt-official/mdi-1415facde30a25cf.py
SHA256: 29271121483f2c5fabe6b0f0232602bcc32f9d0a0ccc69ad553149a5706d8199
Historical source: rescued/part2/ports/mainwindows/pyqt-official/mdi-1415facde30a25cf.py
SHA256: 4a7cab42d4c0c13dd09e5c098e6758007f81371fbb90b832d25c1f44e055609c
"""

from collections.abc import Callable
from typing import Any

PAGE_SIZE = 100
_PANELS: list[Any] = []
Rows = tuple[tuple[str, str, str], ...]


def checked(text: str) -> str:
    """Refuse characters that Qt may change or that can split table fields."""
    if any(
        char in text for char in ("\0", "\u00a0", "\u2028", "\u2029", "\r", "\n", "\t")
    ):
        raise ValueError("A glyph field contains unsupported whitespace or NUL.")
    text.encode("utf-8")
    return text


def codes(field: str) -> tuple[int, ...]:
    """Parse the public catalogue's U+ tokens into distinct Unicode scalars."""
    values = set()
    checked(field)
    for token in field.split():
        digits = token.removeprefix("U+")
        if (
            not token.startswith("U+")
            or not 4 <= len(digits) <= 6
            or any(char not in "0123456789abcdefABCDEF" for char in digits)
        ):
            raise ValueError("Invalid Unicode token: " + token)
        number = int(digits, 16)
        if not 0 <= number <= 0x10FFFF or 0xD800 <= number <= 0xDFFF:
            raise ValueError("Invalid Unicode scalar: " + token)
        values.add(number)
    return tuple(sorted(values))


def unicode_text(values: tuple[int, ...]) -> str:
    """Format all code points, including non-BMP values, without Qt conversion."""
    return " ".join(f"U+{number:04X}" for number in values)


TITLE = "Glyph Snapshot Diff"
Snapshot = dict[str, tuple[tuple[int, ...], str, int | None]]
Changes = tuple[tuple[str, str, str, str], ...]


def snapshot(table: Any) -> Snapshot:
    """Detach one complete catalogue, retaining epoch precision when available."""
    rows = table.rows
    epochs = table.epochs if table.epochs is not None else (None,) * len(rows)
    if len(rows) != len(epochs):
        raise ValueError("Modification epochs do not cover every glyph.")
    result = {}
    for (name, field, modified), epoch in zip(rows, epochs, strict=True):
        checked(name)
        checked(modified)
        if not name or name in result:
            raise ValueError("Missing or duplicate glyph name.")
        if epoch is not None and type(epoch) is not int:
            raise ValueError("Modification epochs must be integers or None.")
        result[name] = (codes(field), modified, epoch)
    return result


def date_text(record: tuple[tuple[int, ...], str, int | None]) -> str:
    """Show subsecond changes that the catalogue's formatted date cannot show."""
    _, modified, epoch = record
    return (modified or "(unset)") + (f" [{epoch} ms]" if epoch is not None else "")


def diff_rows(first: Snapshot, newest: Snapshot) -> Changes:
    """Compare names, Unicode sets and exact modification values to the baseline.

    Renames appear as removed plus added glyphs. A surviving glyph may appear
    in both Re-encoded and Modified; neither fact suppresses the other.
    """
    added = [
        ("Added", name, "", unicode_text(newest[name][0]) or "(unencoded)")
        for name in sorted(newest.keys() - first.keys())
    ]
    removed = [
        ("Removed", name, unicode_text(first[name][0]) or "(unencoded)", "")
        for name in sorted(first.keys() - newest.keys())
    ]
    reencoded, modified = [], []
    for name in sorted(first.keys() & newest.keys()):
        old, new = first[name], newest[name]
        if old[0] != new[0]:
            reencoded.append(
                (
                    "Re-encoded",
                    name,
                    unicode_text(old[0]) or "(unencoded)",
                    unicode_text(new[0]) or "(unencoded)",
                )
            )
        if old[1:] != new[1:]:
            modified.append(("Modified", name, date_text(old), date_text(new)))
    return tuple(added + removed + reencoded + modified)


def diff_text(rows: Changes) -> str:
    """Copy the full baseline diff for a FontLab change-review handoff."""
    return "Category\tGlyph\tFirst snapshot\tNewest snapshot\n" + "".join(
        "\t".join(row) + "\n" for row in rows
    )


def show(qt: Any, parent: Any, capture: Callable[[], Any] | None = None) -> Any:
    """Open the retained comparison; ``parent`` stays for the original signature."""
    from fontlab_python_lessons.script_window import show_window
    import fly.ap.core.scripting as scripting  # noqa: PLR0402 - Fly dotted-import contract
    import fly.ap.glyphs.catalog.model as catalogue
    from fly.ap.ui import FlyWidget, set_help

    gui = qt.QtGui
    capture_font = catalogue.capture if capture is None else capture

    class Panel(FlyWidget):
        """The first and the newest capture, shown as pages of changed glyphs."""

        big = True

        def build(self) -> None:
            page = self.add_page("Changes")
            self.baseline: Snapshot | None = None
            self.latest: Snapshot | None = None
            self.package_id: int | None = None
            self.change_rows: Changes = ()
            self.page_rows: Changes = ()
            self.display_cache: Changes = ()
            self.page_number = 0
            self.capture_number = 0
            self.count_line = gui.QLabel("No baseline captured", page.widget)
            page.process.addWidget(self.count_line)
            self.diff_view = gui.QTableView(page.widget)
            self.data_model = gui.QStandardItemModel(page.widget)
            self.data_model.setHorizontalHeaderLabels(
                ["Change", "Glyph", "First snapshot", "Newest snapshot"]
            )
            self.diff_view.setModel(self.data_model)
            self.diff_view.horizontalHeader().setStretchLastSection(True)
            set_help(self.diff_view, "Changes", "Glyphs that differ between the two captures.")
            page.process.addWidget(self.diff_view, 1)
            buttons = [
                self.button(label, action, text)
                for label, action, text in (
                    ("Previous", lambda: self.change_page(-1), "Shows the page before."),
                    ("Next", lambda: self.change_page(1), "Shows the next page."),
                    ("Copy All Diff", self.copy_diff, "Copies every change."),
                    ("Reset Baseline", self.reset_baseline, "Starts a new comparison."),
                    ("Capture Latest", self.capture_latest, "Compares the font now with the first capture."),
                )
            ]
            self.set_actions(page, more=buttons, primary=buttons[-1])
            self.set_status("Capture reads the current font.")
            self.perform(self.capture_latest)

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

        def read_current(self, *, reset: bool) -> tuple[int, Snapshot]:
            expected = None if reset else self.package_id
            package = scripting.current_package(expected)
            if package is None:
                raise ValueError(
                    "The current font is missing or changed; use Reset Baseline for a different font."
                )
            identity = int(package.id)
            records = snapshot(capture_font())
            if scripting.current_package(identity) is None:
                raise ValueError("The current font changed during capture.")
            return identity, records

        def capture_latest(self) -> None:
            identity, records = self.read_current(reset=False)
            baseline = records if self.baseline is None else self.baseline
            changes = diff_rows(baseline, records)
            self.baseline, self.latest = baseline, records
            self.package_id, self.change_rows = identity, changes
            self.capture_number += 1
            self.page_number = 0
            self.display_page()
            self.set_status(
                f"First capture compared with capture {self.capture_number}. Reset Baseline starts a new comparison."
            )

        def reset_baseline(self) -> None:
            identity, records = self.read_current(reset=True)
            self.package_id, self.baseline, self.latest = identity, records, records
            self.change_rows, self.page_number, self.capture_number = (), 0, 1
            self.display_page()
            self.set_status(
                "New baseline captured. Make changes in FontLab, then Capture Latest."
            )

        def change_page(self, direction: int) -> None:
            self.page_number = max(0, self.page_number + direction)
            self.display_page()

        def display_page(self) -> None:
            last = max(0, (len(self.change_rows) - 1) // PAGE_SIZE)
            self.page_number = min(self.page_number, last)
            start = self.page_number * PAGE_SIZE
            page = self.change_rows[start : start + PAGE_SIZE]
            self.data_model.setRowCount(len(page))
            for row_index, row in enumerate(page):
                for column, text in enumerate(row):
                    if (
                        row_index < len(self.display_cache)
                        and self.display_cache[row_index][column] == text
                    ):
                        continue
                    item = gui.QStandardItem(text)
                    item.setEditable(False)
                    self.data_model.setItem(row_index, column, item)
            self.display_cache, self.page_rows = page, page
            counts = {
                label: sum(row[0] == label for row in self.change_rows)
                for label in ("Added", "Removed", "Re-encoded", "Modified")
            }
            self.count_line.setText(
                " · ".join(
                    f"{count} {label.lower()}" for label, count in counts.items()
                )
                + f" · page {self.page_number + 1}/{last + 1}"
            )

        def copy_diff(self) -> None:
            if self.baseline is None:
                raise ValueError("Capture a baseline before copying a diff.")
            gui.QApplication.clipboard().setText(diff_text(self.change_rows))
            self.set_status("Complete first-to-newest diff copied.")

        def close(self) -> None:
            super().close()
            if self in _PANELS:
                _PANELS.remove(self)

    panel = Panel(TITLE, package=lambda: True)  # the script checks the font itself
    _PANELS.append(panel)
    show_window(panel)
    return panel


def main() -> Any:
    """Use FontLab's existing application and report expected setup refusals."""
    from fly import fl, qt

    parent = fl.MainWindow()
    try:
        return show(qt, parent)
    except (ValueError, RuntimeError, TimeoutError) as error:
        import fly.ap.qt.dialogs as qt_dialogs  # noqa: PLR0402 - Fly module import

        qt_dialogs.run_standard_message_box(
            qt, parent, TITLE, str(error), "Warning", qt.QtGui.QMessageBox.Ok
        )
        return None


if __name__ == "__main__":
    main()
