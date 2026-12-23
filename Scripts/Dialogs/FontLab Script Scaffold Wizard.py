# this_file: Scripts/Dialogs/FontLab Script Scaffold Wizard.py
# SPDX-License-Identifier: Apache-2.0
"""Generate a small Python class which reads the current font.

Setup: Use FontLab 9 with Python 3.11, Fly and fontlabapp.
Choose a class name and a title. Press Preview to see valid Python source. Copy the text into your own script; this tool writes no file.
Why: Generate code as text and quote user titles as data.
Benefit: Start a runnable font-reading script without editing a live font.
All windows are modeless. Preview text can be selected and copied with Cmd+C.
Each Preview captures fresh input; results are observations, not a live monitor.
No font, selection, preferences, clipboard or history writer is called.
A new name or title clears the old source. Escape or Close closes the window. UI imports are lazy.

Independent behaviour rewrite of the Qt/Riverbank classwizard dialog family.
Original idea: Qt examples / Riverbank Computing Limited; Nokia Corporation.
The author supplies these first-party samples under Apache-2.0.
The Qt examples carry BSD headers and collection-level GPL metadata.
No code, helper or asset from these examples is included.
The two archived variants consolidate into this FontLab-specific workflow.
Historical source: rescued/part2/ports/dialogs/pyqt-official/classwizard-035f3fbd2b81479a.py
SHA256: 1d69f1113b8c0a1eb508ee108639dea5bd114fd384ae132c3dd767efa45909fb
Historical source: rescued/part3/pyqt-official-ports/ports/dialogs/pyqt-official/classwizard-035f3fbd2b81479a.py
SHA256: 93b55b89157b47b8676db5ce9e9a64641bf7d6290bc576f2c5af16079beef92d
"""

import keyword
from typing import Any

TITLE = "FontLab Script Scaffold Wizard"


def scaffold(name: str, title: str) -> str:
    """Generate parseable Python. Treat titles as data and identifiers as syntax."""
    reserved = {"fl", "TITLE", "main", "tuple", "str", "ValueError", "print"}
    if not name.isidentifier() or keyword.iskeyword(name) or name in reserved:
        raise ValueError("Use a Python class identifier, such as AuditWidths.")
    return (
        "# this_file: My FontLab Tool.py\n"
        "from fly import fl\n\n"
        f"TITLE: str = {title!r}\n\n"
        f"class {name}:\n"
        "    title: str = TITLE\n\n"
        "    def glyph_names(self) -> tuple[str, ...]:\n"
        '        """Read current names without changing the font."""\n'
        "        font = fl.CurrentFont()\n"
        "        if font is None:\n"
        '            raise ValueError("Open a font first.")\n'
        "        return tuple(glyph.name for glyph in font.glyphs)\n\n"
        "def main() -> tuple[str, ...]:\n"
        '    """Return current-font names for use in your own tool."""\n'
        f"    return {name}().glyph_names()\n\n"
        'if __name__ == "__main__":\n'
        "    print(TITLE)\n"
        "    print(main())\n"
    )


def main() -> Any:
    """Open the scaffold window."""
    from fontlab_python_lessons.script_window import show_window
    from fly import qt
    from fly.ap.ui import FlyWidget, set_help
    from fly.ap.qt.properties import value

    g = qt.QtGui

    class Window(FlyWidget):
        """Two names, and the Python source they make."""

        big = True

        def build(self) -> None:
            page = self.add_page("Scaffold")
            self.class_name, self.title_edit = (
                page.add_row(
                    page.process, label, g.QLineEdit(start), text, stretch=True
                )
                for label, start, text in (
                    ("Python class name", "MyFontTool", "A Python identifier."),
                    ("Tool title", "Inspect current font", "The window title."),
                )
            )
            self.output = g.QPlainTextEdit()
            self.output.setReadOnly(True)
            set_help(self.output, "Python", "Copy this source into your own script.")
            for field in (self.class_name, self.title_edit):
                self.connect(field.textChanged, lambda *args: self.clear_source())
            page.process.addWidget(self.output, 1)
            self.set_actions(
                page, preview=self.preview_source, primary="preview"
            )
            self.preview_source()

        def clear_source(self) -> None:
            """The shown source has the old names; do not let the user copy it."""
            self.output.setPlainText("")
            self.set_status("Press Preview to make the source.")

        def preview_source(self) -> None:
            """Clear old output first; publish complete source or the reason."""
            self.output.setPlainText("")
            try:
                self.output.setPlainText(
                    scaffold(value(self.class_name, "text"), value(self.title_edit, "text"))
                )
                self.set_status("Python ready. Select and copy the code; no file is written.")
            except Exception as error:  # noqa: BLE001 - contain native UI callback failures
                self.set_status(str(error))

    window = Window(TITLE, package=lambda: True)  # no font is needed to open it
    show_window(window, "dialogs_classwizard")
    return window


if __name__ == "__main__":
    main()
