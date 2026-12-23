# this_file: Scripts/Graphics/Glyph Variant Feature Graph.py
# SPDX-License-Identifier: Apache-2.0
"""What: Show directed base-to-variant relationships for the current font.
How: Match an exact final suffix such as alt or ss01. Draw each base -> variant
pair and produce individual OpenType substitution statements in font order.
Why: A feature draft is easier to review when its name relationships are visible.
Usage: Enter a suffix without the dot, Refresh, then Copy Result. Paste the
statements into a chosen feature in FontLab and compile there after review.
Benefit: Inspect proposed substitutions before use.
The graph infers names only; it does not read, validate or compile feature code.
The full text draft is retained; the scene shows at most 100 pairs.

Setup: FontLab 9, Python 3.11, Fly and fontlabapp. Modeless; no font writes.
Independent rewrite of the Qt diagramscene example idea (Qt/Nokia, Riverbank).
Based on the author's own FontLab sample, Apache-2.0.
No upstream code or assets copied.
Historical source: rescued/part2/ports/graphicsview/pyqt-official/diagramscene-1ca857d797199ecf.py
SHA256: 9a955af5875f27bba1baad27d5c508910c80a5ec6463d7cb00890e983322fe56
Historical source: rescued/part3/pyqt-official-ports/ports/graphicsview/pyqt-official/diagramscene-1ca857d797199ecf.py
SHA256: 2f1d99279f78a43459928e59388681eb4ded7a85f0bd7b3cb6a7593980d05f1e
"""

TITLE = "Glyph Variant Feature Graph"
KEY = "graphics_diagramscene"
HELP = (
    "Map exact suffix variants and copy a substitution draft; no features are changed."
)

from time import monotonic
from typing import Any


def check_names(names: tuple[str, ...]) -> tuple[str, ...]:
    """Refuse names that cannot survive plain-text proof transfer exactly."""
    if len(set(names)) != len(names):
        raise ValueError("Duplicate glyph names; refresh the font.")
    for name in names:
        if not name or any(
            c.isspace() or c == "/" or ord(c) < 32 or 0xD800 <= ord(c) <= 0xDFFF
            for c in name
        ):
            raise ValueError("A glyph name cannot be transferred as exact slash text.")
    return names


def capture_names() -> tuple[str, ...]:
    """Use App's bounded double-read capture; never access native glyph caches."""
    import fly.ap.glyphs.catalog.model as catalog

    deadline = monotonic() + 2.0
    names = check_names(
        tuple(row[0] for row in catalog.capture(deadline=deadline).rows)
    )
    if monotonic() >= deadline:
        raise TimeoutError("Glyph-name transfer expired; refresh again.")
    return names


def variant_edges(names: tuple[str, ...], suffix: str) -> tuple[tuple[str, str], ...]:
    """Resolve exact terminal suffixes; do not infer a missing base glyph."""
    import re

    if re.fullmatch(r"[A-Za-z_][A-Za-z_0-9]*", suffix) is None:
        raise ValueError("Enter an ASCII suffix without a dot, for example ss01.")
    known = set(check_names(names))
    ending = "." + suffix
    edges = tuple(
        (name[: -len(ending)], name)
        for name in names
        if name.endswith(ending) and name[: -len(ending)] in known
    )
    if not edges:
        raise ValueError(
            "No matching base/variant pairs. Orphan variants have no base."
        )
    return edges


def feature_draft(edges: tuple[tuple[str, str], ...]) -> str:
    """Use escaped feature names; refuse names outside the feature-name grammar."""
    import re

    statements = ["# Draft only; choose a feature and compile in FontLab."]
    for base, variant in edges:
        if any(
            re.fullmatch(r"[A-Za-z_][A-Za-z_0-9.*+:^|~\-]{0,62}", n) is None
            and n != ".notdef"
            for n in (base, variant)
        ):
            raise ValueError(
                "A glyph name cannot be emitted as an OpenType feature name."
            )
        # Escape every name, including feature-language keywords.
        left, right = "\\" + base, "\\" + variant
        statements.append(f"sub {left} by {right};")
    return "\n".join(statements)


def panel_type(qt: Any) -> type:
    """The window class; it needs the App window, so it is made inside FontLab."""
    from fly.ap.qt.properties import value
    from fly.ap.ui import FlyWidget, set_help

    gui = qt.QtGui

    class Panel(FlyWidget):
        """The graph of base and variant glyphs above the feature draft."""

        big = True

        def __init__(self) -> None:
            super().__init__(TITLE)

        def build(self) -> None:
            page = self.add_page("Graph")
            self.result = ""
            self.names: tuple[str, ...] = ()
            self.suffix_entry = page.process_row(
                "Suffix", gui.QLineEdit(page.widget), "The end of a variant name, without its dot."
            )
            self.suffix_entry.setText("alt")
            self.connect(self.suffix_entry.returnPressed, self.refresh_graph)
            self.canvas = gui.QGraphicsScene(page.widget)
            self.viewer = gui.QGraphicsView(self.canvas, page.widget)
            set_help(self.viewer, "Graph", "Each arrow goes from a base glyph to its variant.")
            self.preview_height = 300
            self.set_preview(self.viewer)  # the drawing takes the preview place
            self.preview_box.show()
            self.output_box = gui.QPlainTextEdit(page.widget)
            self.output_box.setReadOnly(True)
            set_help(self.output_box, "Feature draft", HELP)
            page.process.addWidget(self.output_box, 1)
            copy = gui.QPushButton("Copy Result", self.widget)
            set_help(copy, "Copy Result", "Copies the feature draft.")
            self.connect(copy.clicked, lambda *args: self.copy_result())
            self.set_actions(page, refresh=self.refresh_graph, more=[copy], primary=copy)
            self.refresh_graph()

        def refresh_graph(self) -> None:
            """Read the names again and redraw; a failure leaves no old result."""
            try:
                self.clear_result()
                self.names = capture_names()
                self.draw_scene()
            except Exception as error:  # noqa: BLE001 - native UI boundary, including TimeoutError
                self.clear_result()
                self.set_status(str(error))

        def publish(self, text: str) -> None:
            """Publish only exact text; reject Qt normalization before enabling Copy."""
            self.output_box.setPlainText(text)
            if str(self.output_box.toPlainText()) != text:
                raise ValueError("Qt changed the result text; no copy is available.")
            self.result = text

        def clear_result(self) -> None:
            """Drop native item wrappers before scene.clear deletes their objects."""
            self.names, self.result = (), ""
            self.canvas.clear()
            self.output_box.setPlainText("")

        def draw_scene(self) -> None:
            """Draw a clear directed edge for each pair; retain full names in text."""
            edges = variant_edges(
                self.names, str(value(self.suffix_entry, "text"))
            )
            draft = feature_draft(edges)
            # Theme text colour: the default black is unreadable in the dark theme.
            ink = value(self.widget, "palette").color(gui.QPalette.WindowText)
            pen = gui.QPen(ink)
            for index, (base, variant) in enumerate(edges[:100]):
                y = float(index * 48)
                for text, x in ((base, 0.0), (variant, 320.0)):
                    item = self.canvas.addSimpleText(text)
                    item.setBrush(gui.QBrush(ink))
                    item.setPos(x, y)
                self.canvas.addLine(210.0, y + 14.0, 300.0, y + 14.0, pen)
                self.canvas.addLine(300.0, y + 14.0, 290.0, y + 9.0, pen)
                self.canvas.addLine(300.0, y + 14.0, 290.0, y + 19.0, pen)
            # Scroll instead of shrinking large graphs to unreadable text.
            self.canvas.setSceneRect(self.canvas.itemsBoundingRect())
            self.publish(draft)
            self.scene_summary = f"First {min(100, len(edges))} of {len(edges)} pairs shown; full draft available."
            self.set_status(self.scene_summary)

        def copy_result(self) -> None:
            if not self.result:
                self.set_status("Refresh to prepare a result before copying.")
                return
            gui.QApplication.clipboard().setText(self.result)
            self.set_status("Copied. Paste into the relevant FontLab text field or review file.")

    return Panel


def main() -> Any:
    """Open the window and keep it until Close."""
    from fontlab_python_lessons.script_window import show_window
    from fly import qt

    window = panel_type(qt)()
    show_window(window, KEY)
    return window

if __name__ == "__main__":
    main()
