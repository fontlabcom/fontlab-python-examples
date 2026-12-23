# this_file: Scripts/Text/Feature Code Draft.py
# SPDX-License-Identifier: Apache-2.0
"""What: Edit a local OpenType feature-code draft with syntax colour.

How: Mark keywords, quoted strings and comments. Keep all edits in the text
editor. Colour gives lexical guidance; it does not compile the feature code.

Why: Experimental code needs a separate workspace before use in a font.

Usage: Edit text or Load a UTF-8 file. Insert Names adds current-font glyph
names as a comment. Copy or Export New transfers the draft for further use.

Benefit: Prepare feature code beside the font without changing its features.

Setup: FontLab 9, Python 3.11, Fly and fontlabapp. Panels stay open beside the
font. Export uses a new absolute path and never overwrites an existing file.

Idea from the Qt/PyQt examples (Riverbank Computing, Nokia, 2010-2013).
Independent rewrite. Apache-2.0.
"""

TITLE = "Feature Code Draft"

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


def feature_spans(text: str) -> list[tuple[int, int, str]]:
    """Tokenize one line; comments and quoted strings shield embedded keywords.

    Return Qt UTF-16 offsets, including supplementary characters before a token.
    This small lexer does not compile features or validate their semantics.
    """
    import re

    pattern = r'#[^\n]*|"(?:\\.|[^"\\])*"|(?<![\w.@-])(?:feature|lookup|sub|by|from|pos|enum|script|language|languagesystem|include|markClass|table|substitute|position|ignore|lookupflag|anchor|parameters|rsub|reversesub)(?![\w.@-])'
    result = []
    for token in re.finditer(pattern, text):
        word = token.group()
        kind = (
            "comment"
            if word.startswith("#")
            else "string"
            if word.startswith('"')
            else "keyword"
        )
        start = len(text[: token.start()].encode("utf-16-le")) // 2
        size = len(word.encode("utf-16-le")) // 2
        result.append((start, size, kind))
    return result


def _populate(panel: Any, qt: Any) -> None:
    """Retain the highlighter until it is detached during safe teardown."""
    from fly.ap.qt.properties import value
    from fly.ap.ui import set_help

    gui = qt.QtGui
    panel.editor = gui.QPlainTextEdit(panel.page.widget)
    panel.editor.setPlainText(
        "# OpenType feature draft. Colour does not imply compilation.\n"
    )
    set_help(panel.editor, "Feature code", "An OpenType draft. It is not compiled.")
    panel.stack.addWidget(panel.editor, 1)
    panel.source = gui.QLineEdit(panel.page.widget)
    panel.source.setPlaceholderText("Absolute UTF-8 .fea source path")
    set_help(panel.source, "Source file", "An absolute path to a .fea file to load.")
    source_row = gui.QHBoxLayout()
    source_row.addWidget(panel.source, 1)
    panel.stack.addLayout(source_row)

    # Keep missing capability readable; do not import another Qt binding.
    if hasattr(gui, "QSyntaxHighlighter"):

        class Highlighter(gui.QSyntaxHighlighter):
            """Apply only lexical formats; do not let callback errors escape."""

            def highlightBlock(self, text: str) -> None:
                """Colour lexical tokens at Qt UTF-16 offsets."""
                try:
                    for start, length, kind in feature_spans(str(text)):
                        self.setFormat(
                            start,
                            length,
                            gui.QColor(
                                {
                                    "keyword": "#355fba",
                                    "comment": "#638568",
                                    "string": "#a35d39",
                                }[kind]
                            ),
                        )
                except Exception as error:  # noqa: BLE001 - contain native callback/lifecycle failures
                    panel.status.setText(f"Highlight unavailable: {error}")

        panel.highlighter = Highlighter(value(panel.editor, "document"))
    else:
        panel.status.setText("Syntax colouring unavailable")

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

    def insert_names() -> None:
        """Add the current font glyph names as a source comment."""
        panel.editor.insertPlainText(
            check_text("\n# Font glyphs: " + " ".join(capture_names()) + "\n")
        )

    panel.wire(panel.editor.textChanged, panel.edited)
    panel.payload = lambda: read_editor_exact(panel.editor, gui)
    panel.button("Load", load, "Replaces the draft with the source file.", source_row)
    panel.button(
        "Insert Names", insert_names, "Inserts the glyph names as a comment."
    )


def main() -> None:
    """Open through Fly. Never create an application or run a global event loop."""
    from fly import fl, qt

    show(qt, fl.MainWindow())


if __name__ == "__main__":
    main()
