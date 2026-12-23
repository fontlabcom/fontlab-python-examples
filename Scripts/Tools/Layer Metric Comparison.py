# this_file: Scripts/Tools/Layer Metric Comparison.py
# SPDX-License-Identifier: Apache-2.0
"""What: Compare selected glyph-layer measurements with one reference cell.
How: Read complete equal passes of advances, outline bounds and sidebearings.
Calculate signed differences or percentages. Zero denominators stay undefined;
empty outlines keep unavailable dimensions and margins. Never substitute one.
Why: Relative measurements expose proportion and spacing differences directly.
Usage: Select layers in a Font or Glyph window. Choose Advance, Width, Height,
Left or Right. Enter a reference glyph and layer, or leave both blank to use
the first selected occurrence. Choose Difference or Percent. Copy the table.
Benefit: Compare actual selected layers without switching the active master.
The table is tab-separated text. Selection controls the compared layers;
this tool does not add unselected masters, scan named glyph lists or provide
an independent selected-node part/whole calculator.
View > Metrics Table edits metrics; this comparison reports relative values.

Independent behaviour-only rewrite of the metric-comparison idea from Stats.py.
Credit: Vassil Kateliev and Karandash Type Foundry; kateliev/TypeRig, MPL-2.0.
No TypeRig code, comments, icons or resources are included.
Setup: FontLab 9, Python 3.11, Fly and App>=0.2.150.dev0.
"""

from math import isfinite
from threading import current_thread, main_thread
from time import monotonic
from typing import Any

TITLE = "Layer Metric Comparison"
HELP = "Select glyph layers. Blank reference fields use the first occurrence."
FIELDS = (
    ("Measurement: Advance, Width, Height, Left or Right", "Advance"),
    ("Reference glyph", ""),
    ("Reference layer", ""),
    ("Mode: Difference or Percent", "Difference"),
)
CHOICES: dict[int, tuple[str, ...]] = {
    0: ("Advance", "Width", "Height", "Left", "Right"),
    3: ("Difference", "Percent"),
}
_PANELS: list[Any] = []


MetricRow = tuple[
    str, str, float, float | None, float | None, float | None, float | None
]


def read_rows(selected: Any, deadline: float) -> tuple[MetricRow, ...]:
    """Read scalar geometry only; retain empty outlines as unavailable values."""
    import fly.ap.qt.properties as properties

    rows = []
    for item in selected.occurrences:
        if monotonic() >= deadline:
            raise TimeoutError("Metric scan expired; no partial result.")
        name, layer_name = checked(item.glyph_name), checked(item.layer_name)
        if any(char in name + layer_name for char in "\t\n"):
            raise ValueError("Glyph or layer name cannot form a TSV cell.")
        advance = float(properties.value(item.layer, "advanceWidth"))
        width = height = left = right = None
        if int(properties.value(item.layer, "shapesCount")):
            bounds = properties.value(item.layer, "boundingBox")
            if not properties.value(bounds, "isNull") and not properties.value(
                bounds, "isEmpty"
            ):
                width = float(properties.value(bounds, "width"))
                height = float(properties.value(bounds, "height"))
                left = float(properties.value(bounds, "x"))
                right = advance - left - width
        values = (advance, width, height, left, right)
        if any(value is not None and not isfinite(value) for value in values):
            raise ValueError(f"Measurements must be finite: {name} / {layer_name}.")
        rows.append((name, layer_name, *values))
    return tuple(rows)


def capture_metrics() -> tuple[MetricRow, ...]:
    """Use ordered selected-layer captures with equal scalar reads and context."""
    import fly.ap.masters.layers.selection as selection

    if current_thread() is not main_thread():
        raise RuntimeError("Read layer metrics on the main UI thread.")
    deadline = monotonic() + 2.0
    first = selection.capture(deadline)
    rows = read_rows(first, deadline)
    second = selection.capture(deadline)
    other = read_rows(second, deadline)
    final = selection.capture(deadline)
    if monotonic() >= deadline:
        raise TimeoutError("Metric scan expired; no partial result.")
    if first != second or second != final or rows != other:
        raise ValueError("Selected layers or measurements changed; refresh again.")
    if not rows:
        raise ValueError("Select at least one glyph layer first.")
    return rows


def build_output(fields: tuple[str, ...]) -> str:
    """Compare every occurrence to an explicit reference; preserve real zeros."""
    measurement, glyph_name, layer_name, mode = fields
    labels = ("Advance", "Width", "Height", "Left", "Right")
    if measurement not in labels or mode not in ("Difference", "Percent"):
        raise ValueError("Choose a listed measurement and Difference or Percent.")
    rows = capture_metrics()
    if bool(glyph_name) != bool(layer_name):
        raise ValueError("Enter both reference names or leave both blank.")
    reference = (
        rows[0]
        if not glyph_name
        else next((row for row in rows if row[:2] == (glyph_name, layer_name)), None)
    )
    if reference is None:
        raise ValueError("The reference glyph and layer must be selected.")
    index = labels.index(measurement) + 2
    base = reference[index]
    lines = ["Glyph\tLayer\tValue\tCompared"]
    for row in rows:
        value = row[index]
        compared = "Unavailable"
        if value is not None and base is not None:
            if mode == "Difference":
                result = value - base
            elif base == 0:
                result = None
                compared = "Undefined (zero reference)"
            else:
                result = value / base * 100
            if result is not None:
                if not isfinite(result):
                    raise ValueError("Compared measurement must be finite.")
                compared = f"{result:g}"
        text = "Unavailable" if value is None else f"{value:g}"
        lines.append(f"{row[0]}\t{row[1]}\t{text}\t{compared}")
    return "\n".join(lines)


def checked(text: str) -> str:
    """Refuse characters that the Qt bridge or proof syntax can change."""
    if any(char in text for char in ("\0", "\u00a0", "\u2028", "\u2029", "\r")):
        raise ValueError("Text contains NUL, NBSP, CR or a Unicode line separator.")
    try:
        text.encode("utf-8")
    except UnicodeError as error:
        raise ValueError("Text contains an invalid Unicode surrogate.") from error
    return text


def show(qt: Any, parent: Any) -> Any:
    """Open the retained comparison window; ``parent`` stays for the original signature."""
    from fontlab_python_lessons.script_window import show_window
    from fly.ap.qt.properties import value
    from fly.ap.ui import FlyWidget, set_help

    gui = qt.QtGui

    class Panel(FlyWidget):
        """The reference choices, the measured table text and a copy of it."""

        big = True

        def build(self) -> None:
            page = self.add_page("Compare")
            self.input_boxes: list[Any] = []
            for index, (label, initial) in enumerate(FIELDS):
                if index in CHOICES:
                    item = gui.QComboBox(page.widget)
                    item.addItems(list(CHOICES[index]))
                    item.setCurrentIndex(CHOICES[index].index(initial))
                else:
                    item = gui.QLineEdit(page.widget)
                    item.setText(initial)
                page.add_row(
                    page.process, label.partition(":")[0], item,
                    f"{label}. {HELP}", stretch=index not in CHOICES
                )
                self.input_boxes.append(item)
            self.output_box = gui.QPlainTextEdit(page.widget)
            self.output_box.setReadOnly(True)
            set_help(self.output_box, "Comparison", "Each selected layer against the reference.")
            page.process.addWidget(self.output_box, 1)
            self.copy_button = gui.QPushButton("Copy Fresh Result", self.widget)
            set_help(
                self.copy_button,
                "Copy Fresh Result",
                "Measures again and puts the table on the clipboard.",
            )
            self.connect(self.copy_button.clicked, lambda *args: self.copy_output())
            self.set_actions(
                page,
                refresh=self.refresh_output,
                more=[self.copy_button],
                primary=self.copy_button,
            )
            self.refresh_output()

        def fresh_output(self) -> str:
            """Recapture live input; never export a previous font's result."""
            fields = tuple(
                checked(
                    str(value(item, "currentText" if index in CHOICES else "text"))
                )
                for index, item in enumerate(self.input_boxes)
            )
            return checked(build_output(fields))

        def refresh_output(self) -> None:
            """Replace the result atomically; clear stale output after a refusal."""
            try:
                self.output_box.setPlainText(self.fresh_output())
                self.set_status("Result refreshed.")
            except (ValueError, RuntimeError, TimeoutError) as error:
                self.output_box.setPlainText("")
                self.set_status(str(error))

        def copy_output(self) -> None:
            """Read again before copying a FontLab-consumable proof or table."""
            try:
                text = self.fresh_output()
                if not text:
                    raise ValueError("No matching output to copy.")
                gui.QApplication.clipboard().setText(text)
                self.output_box.setPlainText(text)
                self.set_status("Fresh result copied.")
            except (ValueError, RuntimeError, TimeoutError) as error:
                self.output_box.setPlainText("")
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
    """Open inside FontLab's existing application and main window."""
    from fly import fl, qt

    try:
        show(qt, fl.MainWindow())
    except (ValueError, RuntimeError, TimeoutError) as error:
        print(f"{TITLE}: {error}")


if __name__ == "__main__":
    main()
