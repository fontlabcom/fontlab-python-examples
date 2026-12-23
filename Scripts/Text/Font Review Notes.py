# this_file: Scripts/Text/Font Review Notes.py
# SPDX-License-Identifier: Apache-2.0
"""What: Edit Markdown notes beside the current FontLab font.

How: Keep notes in a local text document. Add a font heading or checklist.

Why: Review notes need glyph references without changes to glyph note fields.

Usage: Type notes or Load a UTF-8 file from an absolute path. Select Font Heading
to add current-font names. Copy or Export New transfers the notes.

Benefit: Keep a clear checklist for spacing, accents and other review tasks.

Setup: FontLab 9, Python 3.11, Fly and fontlabapp. Panels stay open beside the
font. Export uses a new absolute path and never overwrites an existing file.

Idea from the Qt/PyQt examples (Riverbank Computing, Nokia, 2010-2013).
Independent rewrite. Apache-2.0.
"""

TITLE = "Font Review Notes"

from pathlib import Path
from typing import Any

_PANELS: list[Any] = []


def capture_names() -> tuple[str, ...]:
    """Read the current font's glyph names. Refuse missing or unstable font context."""
    from fly.ap.glyphs.catalog.model import capture

    return tuple(row[0] for row in capture().rows)


def check_text(text: str) -> str:
    """Reject character classes that can change in a Qt plain-text document."""
    classes = []
    for character, label in (
        ("\x00", "NUL"),
        ("\u00a0", "NBSP (U+00A0); replace with a normal space"),
        ("\u2028", "U+2028 line separator"),
        ("\u2029", "U+2029 paragraph separator"),
        ("\r", "CR line ending"),
    ):
        if character in text:
            classes.append(label)
    if any(0xD800 <= ord(character) <= 0xDFFF for character in text):
        classes.append("lone surrogate")
    if classes:
        raise ValueError(
            "Unsupported text: " + ", ".join(classes) + ". Content retained; no export."
        )
    return text


def set_plain_exact(editor: Any, text: str) -> None:
    """Set checked text and verify the result. Restore the old text on mismatch."""
    check_text(text)
    previous = str(editor.toPlainText())
    editor.setPlainText(text)
    if str(editor.toPlainText()) != text:
        editor.setPlainText(previous)
        raise ValueError(
            "Qt plain-text normalization changed the text (line endings or unsupported characters). Content retained; no export."
        )


def read_editor_exact(editor: Any, gui: Any) -> str:
    """Check an export in a detached editor so draft text and Undo stay intact."""
    text = check_text(str(editor.toPlainText()))
    probe = gui.QPlainTextEdit()
    try:
        set_plain_exact(probe, text)
    finally:
        probe.deleteLater()
    return text


def export_new(filename: str, text: str) -> None:
    """Export UTF-8 to a new absolute path. Refuse existing files and links."""
    path = Path(filename).expanduser()
    if not path.is_absolute():
        raise ValueError("Enter an absolute destination path.")
    check_text(text).encode("utf-8")
    with path.open("x", encoding="utf-8", newline="") as stream:
        stream.write(text)


def show(qt: Any, parent: Any) -> Any:
    """Open the retained draft window; ``parent`` stays for the original signature."""
    from fontlab_python_lessons.draft_window import show_draft

    return show_draft(qt, TITLE, _populate, _PANELS)


def review_heading(names: tuple[str, ...]) -> str:
    """Make a Markdown checklist header from a complete font name snapshot."""
    if not names:
        raise ValueError("The current font has no glyphs to review.")
    return (
        f"\n## Font review: {len(names)} glyphs\n"
        + " ".join("/" + name for name in names)
        + "\n- [ ] \n"
    )


def _populate(panel: Any, qt: Any) -> None:
    """Use literal text so pasted HTML cannot become document markup."""
    from fly.ap.qt.properties import value
    from fly.ap.ui import set_help

    gui = qt.QtGui
    panel.editor = gui.QPlainTextEdit(panel.page.widget)
    panel.editor.setPlaceholderText(
        "# Review notes\n- [ ] Check spacing\n- [ ] Check accents"
    )
    set_help(panel.editor, "Notes", "The review notes, as plain text.")
    panel.stack.addWidget(panel.editor, 1)
    panel.source = gui.QLineEdit(panel.page.widget)
    panel.source.setPlaceholderText("Absolute UTF-8 notes source path")
    set_help(panel.source, "Source file", "An absolute path to UTF-8 notes to load.")
    source_row = gui.QHBoxLayout()
    source_row.addWidget(panel.source, 1)
    panel.stack.addLayout(source_row)

    def load() -> None:
        """Load checked UTF-8 text while retaining the previous draft on failure."""
        if panel.dirty:
            raise ValueError("Export the draft before loading another file.")
        path = Path(str(value(panel.source, "text"))).expanduser()
        if not path.is_absolute():
            raise ValueError("Enter an absolute source path.")
        with path.open(
            encoding="utf-8-sig", errors="surrogatepass", newline=None
        ) as stream:
            had_bom = stream.buffer.peek(3).startswith(b"\xef\xbb\xbf")
            text = stream.read()
            endings = stream.newlines or ()
        if isinstance(endings, str):
            endings = (endings,)
        notes = []
        if any("\r" in ending for ending in endings):
            notes.append("Line endings converted to LF.")
        if had_bom:
            notes.append("BOM removed.")
        was_dirty = panel.dirty
        try:
            set_plain_exact(panel.editor, text)
        except ValueError:
            panel.dirty = was_dirty
            raise
        panel.dirty = False
        panel.status.setText(
            " ".join(["Loaded.", *notes, "Edits stay local until Export New."])
        )

    panel.wire(panel.editor.textChanged, panel.edited)
    panel.payload = lambda: read_editor_exact(panel.editor, gui)
    panel.button("Load", load, "Replaces the notes with the source file.", source_row)
    panel.button(
        "Font Heading",
        lambda: panel.editor.insertPlainText(
            check_text(review_heading(capture_names()))
        ),
        "Inserts a heading with the glyph count of the current font.",
    )
    panel.button(
        "Checklist",
        lambda: panel.editor.insertPlainText("\n- [ ] "),
        "Inserts an empty checklist line.",
    )


def main() -> None:
    """Open through Fly. Never create an application or run a global event loop."""
    from fly import fl, qt

    show(qt, fl.MainWindow())


if __name__ == "__main__":
    main()
