# this_file: Scripts/Dialogs/Font Glyph Inventory Tabs.py
# SPDX-License-Identifier: Apache-2.0
"""Inspect glyph counts, names and Unicode assignments in three tabs.

Setup: Use FontLab 9 with Python 3.11, Fly and fontlabapp.
Click Refresh after font changes. General gives exact counts, Names keeps font order, and Unicode groups all assigned glyph names. Select and copy text from any tab.
Why: Separate summary, names and Unicode into read-only tabs.
Benefit: Copy a complete font inventory without changing glyph metadata.
All windows are modeless. Preview text can be selected and copied with Cmd+C.
Each Refresh captures fresh input; results are observations, not a live monitor.
No font, selection, preferences, clipboard or history writer is called.
The App Names panel owns signals, Escape and Close. UI imports are lazy.

Independent behaviour rewrite of the Qt/Riverbank tabdialog dialog family.
Original idea: Qt examples / Riverbank Computing Limited; Nokia Corporation.
The author supplies these first-party samples under Apache-2.0.
The Qt examples carry BSD headers and collection-level GPL metadata.
No code, helper or asset from these examples is included.
The two archived variants consolidate into this FontLab-specific workflow.
Historical source: rescued/part2/ports/dialogs/pyqt-official/tabdialog-dab5fd4c94ec518d.py
SHA256: f0429bb770550780ba27dd2def628e0189a5665595501f32dfb1ebf9ef98c7c0
Historical source: rescued/part3/pyqt-official-ports/ports/dialogs/pyqt-official/tabdialog-dab5fd4c94ec518d.py
SHA256: 6fd6f74eddf5d3579fc8b46e70fab7de6444cd70d41a2776c1ca437b345fc2bf
"""

from time import monotonic
from typing import Any

TITLE = "Font Glyph Inventory Tabs"


def glyph_rows() -> tuple[tuple[str, tuple[int, ...]], ...]:
    """Adapt App's fenced table. Refuse a missing font or a partial observation.

    The existing App helper owns native double reads and package/font/master
    fences. Convert its Unicode display column under the same deadline only.
    """
    from fly.ap.glyphs.catalog.model import capture

    deadline = monotonic() + 2.0
    table = capture(deadline=deadline)
    rows: list[tuple[str, tuple[int, ...]]] = []
    for name, codes, _stamp in table.rows:
        if monotonic() >= deadline:
            raise TimeoutError("Font scan expired; no partial result.")
        scalars = tuple(int(token.removeprefix("U+"), 16) for token in codes.split())
        if any(0xD800 <= code <= 0xDFFF for code in scalars):
            raise ValueError("Unreadable Unicode scalar assignment.")
        rows.append((name, scalars))
    if monotonic() >= deadline:
        raise TimeoutError("Font scan expired; no partial result.")
    return tuple(rows)


def inventory(rows: tuple[tuple[str, tuple[int, ...]], ...]) -> tuple[str, str, str]:
    """Return three plain-text pages. Preserve duplicate codepoint assignments."""
    mapping: dict[int, list[str]] = {}
    for name, codes in rows:
        for code in dict.fromkeys(codes):
            mapping.setdefault(code, []).append(name)
    summary = (
        f"Glyphs: {len(rows)}\nEncoded glyphs: {sum(bool(c) for _, c in rows)}"
        f"\nDistinct codepoints: {len(mapping)}"
    )
    return (
        summary,
        "\n".join(n for n, _ in rows),
        "\n".join(f"U+{c:04X}  " + ", ".join(mapping[c]) for c in sorted(mapping)),
    )


def main() -> Any:
    """Open the inventory window."""
    from fontlab_python_lessons.script_window import show_window
    from fly import qt
    from fly.ap.ui import FlyWidget, set_help

    g = qt.QtGui

    class Window(FlyWidget):
        """Three views of one inventory: counts, names and Unicode values."""

        big = True

        def build(self) -> None:
            self.outputs: list[Any] = []
            for title, text in (
                ("General", "Exact counts."),
                ("Names", "All glyph names in font order."),
                ("Unicode", "Glyph names grouped by Unicode value."),
            ):
                page = self.add_page(title)
                editor = g.QPlainTextEdit()
                editor.setReadOnly(True)
                set_help(editor, title, text + " Select and copy the text.")
                page.process.addWidget(editor, 1)
                self.outputs.append(editor)
                self.set_actions(page, refresh=self.preview_inventory, primary="refresh")
            self.preview_inventory()

        def preview_inventory(self) -> None:
            """Clear old output first; publish complete results or the reason."""
            for editor in self.outputs:
                editor.setPlainText("")
            try:
                for editor, text in zip(self.outputs, inventory(glyph_rows()), strict=True):
                    editor.setPlainText(text)
                status = "Refresh after font changes."
            except Exception as error:  # noqa: BLE001 - contain native UI callback failures
                status = str(error)
            for index in range(3):
                self.set_status(status, self.tabs.widget(index))

    window = Window(TITLE, package=lambda: True)  # no font is needed to open it
    show_window(window, "dialogs_tabdialog")
    return window


if __name__ == "__main__":
    main()
