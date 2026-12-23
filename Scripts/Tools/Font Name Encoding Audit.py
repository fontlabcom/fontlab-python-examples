# this_file: Scripts/Tools/Font Name Encoding Audit.py
# SPDX-License-Identifier: Apache-2.0
"""What: Audit current-master naming and credit fields for legacy encoding support.
How: Read the package fields and master twice. Test ASCII, Windows-1252 and
Mac Roman; include a UTF-16-BE byte dump. Report each unencodable code point.
PostScript font names are ASCII-required. Only the current master is read.
Why: Silent replacement characters damage legacy name-table exports.
Usage: Open a font, Refresh Current Font, inspect the JSON and Export New.
Benefit: Give font build scripts a reproducible encoding report.
The fields are source metadata, not the compiled binary name table.

Setup: FontLab 9, Python 3.11, Fly and App draft_signals/qt_properties.
Modeless panel; font data, selection and application preferences stay unchanged.

Independent rewrite of the Qt codecs example idea (Qt/Riverbank Computing;
Nokia Corporation). Based on the author's own FontLab sample, Apache-2.0.
Historical source: rescued/part3/pyqt-official-ports/ports/tools/pyqt-official/codecs-19571722ed96aa9c.py
SHA256: c39fb1bab6762e4b2286af604794547e07de9f5a680b4c671e7882c9a6ac9470
Historical source: rescued/part2/ports/tools/pyqt-official/codecs-19571722ed96aa9c.py
SHA256: fe2257ea8123a18e3995ca919937fd16a02845c939d2ea695fd99cea327cd3a9
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

Capture = tuple[str, dict[str, str]]
_PANELS: list[Any] = []
FIELDS = (
    "familyName",
    "styleName",
    "openTypeNamePreferredFamilyName",
    "openTypeNamePreferredSubfamilyName",
    "copyright",
    "trademark",
    "postscriptFontName",
    "postscriptFullName",
    "openTypeNameCompatibleFullName",
    "styleMapFamilyName",
    "styleMapStyleName",
    "openTypeNameDesigner",
    "openTypeNameManufacturer",
    "openTypeNameVersion",
)


def checked(text: str) -> str:
    """Refuse text that the Qt bridge can change or UTF-8 cannot encode."""
    if any(c in text for c in ("\0", "\r", "\u00a0", "\u2028", "\u2029")):
        raise ValueError("Text contains NUL, CR, NBSP or a Unicode line separator.")
    try:
        text.encode("utf-8")
    except UnicodeError as error:
        raise ValueError("Text contains an invalid Unicode surrogate.") from error
    return text


def capture_info(native: Any = None) -> Capture:
    """Read naming text and master twice from one fenced workspace package.

    Use flPackage.info for the current master's values. Refuse package,
    master or field changes during capture. Other masters remain untouched.
    """
    if native is None:
        from fly import fl

        native = fl
    workspace = native.flWorkspace.instance()
    package = workspace.currentPackage
    if package is None or package.isNull:
        raise ValueError("Open a font first.")
    package_id = int(package.id)
    snapshots: list[Capture] = []
    for _ in range(2):
        current = workspace.currentPackage
        if current is None or current.isNull or int(current.id) != package_id:
            raise ValueError("Current font changed; retry.")
        master = current.master
        if not isinstance(master, str) or not master.strip():
            raise ValueError("Current master must have a name.")
        master = checked(master)
        info = current.info
        values = {field: getattr(info, field) for field in FIELDS}
        if not all(isinstance(value, str) for value in values.values()):
            raise ValueError("Font naming fields must contain text.")
        snapshots.append(
            (master, {field: checked(value) for field, value in values.items()})
        )
        current = workspace.currentPackage
        if (
            current is None
            or current.isNull
            or int(current.id) != package_id
            or current.master != master
        ):
            raise ValueError("Current font or master changed; retry.")
    if snapshots[0] != snapshots[1]:
        raise ValueError("Font names or master changed during capture; retry.")
    return snapshots[0]


def export_new(filename: str, text: str) -> None:
    """Write exact UTF-8 to a new absolute file; refuse overwrite and symlinks."""
    path = Path(filename).expanduser()
    if not path.is_absolute():
        raise ValueError("Enter an absolute path to a NEW output file.")
    checked(text)
    with path.open("x", encoding="utf-8", newline="") as stream:
        stream.write(text)


TITLE = "Font Name Encoding Audit"
HELP = "Refresh reads current-master naming and credit fields. Export a strict encoding JSON report."


def encoding_report(captured: Capture) -> str:
    """Report every strict failure index; never substitute or drop a character."""
    master, info = captured
    records = []
    for field, text in info.items():
        checked(text)
        for encoding in ("ascii", "cp1252", "mac_roman", "utf-16-be"):
            missing = []
            for index, character in enumerate(text):
                try:
                    character.encode(encoding)
                except UnicodeEncodeError:
                    missing.append(
                        {"index": index, "codepoint": f"U+{ord(character):04X}"}
                    )
            data = text.encode(encoding) if not missing else None
            records.append(
                {
                    "field": field,
                    "text": text,
                    "encoding": encoding,
                    "hex": data.hex() if data is not None else None,
                    "ascii_required": field == "postscriptFontName",
                    "ascii_valid": text.isascii()
                    if field == "postscriptFontName"
                    else None,
                    "purpose": "byte dump"
                    if encoding == "utf-16-be"
                    else "legacy encoding check",
                    "unencodable": missing,
                }
            )
    return (
        json.dumps(
            {
                "schema": 2,
                "master": master,
                "scope": f"Current master: {master}",
                "records": records,
            },
            ensure_ascii=True,
            indent=2,
        )
        + "\n"
    )


def show(qt: Any, parent: Any) -> Any:
    """Open the retained report window; ``parent`` stays for the original signature."""
    from fontlab_python_lessons.script_window import show_window
    from fly.ap.qt.properties import value
    from fly.ap.ui import FlyWidget, set_help

    gui = qt.QtGui

    class Panel(FlyWidget):
        """The report, the export path and the two actions."""

        big = True

        def build(self) -> None:
            page = self.add_page("Report")
            self.info: Capture | None = None
            self.preview_text = gui.QPlainTextEdit(page.widget)
            self.preview_text.setReadOnly(True)
            set_help(self.preview_text, "Report", "The encoding report as JSON. " + HELP)
            page.process.addWidget(self.preview_text, 1)
            self.destination = page.add_row(
                page.process,
                "New output file",
                gui.QLineEdit(page.widget),
                "An absolute path to a file that does not exist yet.",
                stretch=True,
            )
            self.export = gui.QPushButton("Export New", self.widget)
            set_help(self.export, "Export New", "Writes the report to the new file.")
            self.connect(self.export.clicked, lambda *args: self.save_output())
            self.set_actions(
                page, refresh=self.refresh_info, more=[self.export], primary=self.export
            )
            self.refresh_info()

        def refresh_info(self) -> None:
            """Read current font names; clear the result when capture fails."""
            try:
                self.info = capture_info()
                self.preview_text.setPlainText(self.build_output())
                self.set_status(f"Current master: {self.info[0]}")
            except (ValueError, RuntimeError, TimeoutError) as error:
                self.info = None
                self.preview_text.setPlainText("")
                self.set_status(str(error))

        def build_output(self) -> str:
            """Build from the complete captured names."""
            if self.info is None:
                raise ValueError("Refresh from an open font first.")
            return encoding_report(self.info)

        def save_output(self) -> None:
            """Export a complete result; never save an old preview after failure."""
            try:
                content = checked(self.build_output())
                export_new(str(value(self.destination, "text")), content)
                self.preview_text.setPlainText(content)
                self.set_status("Output exported. Existing files are never overwritten.")
            except (ValueError, RuntimeError, OSError) as error:
                self.set_status(str(error))

        def close(self) -> None:
            super().close()
            if self in _PANELS:
                _PANELS.remove(self)

    panel = Panel(TITLE)
    _PANELS.append(panel)
    show_window(panel)
    return panel


def main() -> None:
    """Use FontLab's main window and Fly; never construct an application."""
    from fly import fl, qt

    try:
        show(qt, fl.MainWindow())
    except (ValueError, RuntimeError, TimeoutError) as error:
        print(f"{TITLE}: {error}")


if __name__ == "__main__":
    main()
