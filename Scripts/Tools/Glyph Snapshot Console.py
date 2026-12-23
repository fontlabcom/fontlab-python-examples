# this_file: Scripts/Tools/Glyph Snapshot Console.py
# SPDX-License-Identifier: Apache-2.0
# historical source: rescued/part2/ports/insights/timer-batch.py
# historical source sha256: 9bede8e4486e03be3c182cd474084ab6a9200ca2419efb4ae3b2cc70ca78bfaa
# historical source: rescued/part2/ports/insights/owned-repl.py
# historical source sha256: 3b5fb1184dd28f2caa23b1e90eb53308a0d77ead01f5a0bc4fd3cc62bf7d95df
"""Query current-font name, Unicode and modification data with trusted Python.

What: Evaluate short expressions or statements on detached glyph records.
How: Capture once on the UI thread with a glyph-count-scaled deadline and a
Scanning label (at most 120 seconds). Build the namespace once. No worker or conversion timer is used.
Why: Test report expressions without giving the query namespace native handles.
Usage: Capture, enter Python, then Run or press Return. For example,
[g['name'] for g in glyphs if not g['unicode']]. The unicode field is a string
such as "U+0041 U+00C1"; modified is "yyyy-MM-dd HH:mm:ss", or empty if unset.
Select output and copy to a script or report. Capture resets local variables.
Choose the query deadline: 5 seconds by default, at most 60 seconds. A Python
trace guard stops Python loops and restores the earlier host trace. A loop in
native code without Python line events cannot be stopped by this guard.
Code that catches every exception can outlive the time limit.
Benefit: Experiment with real glyph data and keep complete query results.
This runs trusted code in the host process, not a security sandbox. User code
can change detached data. The panel itself calls no font writer.
Setup: FontLab 9, Python 3.11, Fly and App glyph_catalog/draft_signals/scripting.
Independent rewrite of timer-batch and owned-repl.
Based on the author's own FontLab sample, Apache-2.0.
No original source body is redistributed.
"""

import sys
from contextlib import redirect_stdout
from io import StringIO
from time import monotonic
from typing import Any

TITLE = "Glyph Snapshot Console"
HELP = "Capture current-font data, then query glyphs (name, unicode, modified). Copy results with Cmd+C. Code that catches every exception can outlive the time limit."


FIELDS = ("name", "unicode", "modified")
BUILTINS = {
    function.__name__: function
    for function in (
        len,
        sum,
        min,
        max,
        sorted,
        str,
        int,
        float,
        round,
        set,
        list,
        dict,
        tuple,
        any,
        all,
        enumerate,
        zip,
        range,
        bool,
        abs,
        isinstance,
        print,
    )
}


def capture_current(status_line: Any) -> Any:
    """Scale the scan budget up to 120 seconds; never reject a font by size."""
    import fly.ap.glyphs.catalog.model as catalog
    import fly.ap.qt.properties as properties
    import fly.ap.core.scripting as scripting  # noqa: PLR0402 - Fly requires the module alias

    package = scripting.current_package()
    if package is None:
        raise ValueError("Open a font before scanning.")
    count = int(properties.value(package, "glyphsCount"))
    budget = min(120.0, 10.0 + 0.02 * count)
    status_line.setText(f"Scanning {count:,} glyphs (budget {budget:g} s)…")
    status_line.repaint()
    return catalog.capture(deadline=monotonic() + budget)


def snapshot_namespace(rows: tuple[tuple[str, str, str], ...]) -> dict[str, Any]:
    """Build one detached namespace; reuse the single built-in dictionary."""
    return {
        "glyphs": [dict(zip(FIELDS, row)) for row in rows],
        "__builtins__": BUILTINS,
    }


def evaluate(source: str, namespace: dict[str, Any], seconds: float = 5.0) -> str:
    """Bound trusted Python execution; chain global/local traces and restore both."""
    if not 0 < seconds <= 60:
        raise ValueError(
            "Choose a query deadline greater than 0 and at most 60 seconds."
        )
    previous = sys.gettrace()
    if previous is not None and not callable(previous):
        # Refuse an opaque trace object; None permits normal untraced panel slots.
        raise RuntimeError("Time limit unavailable: FontLab already traces this call")
    deadline = monotonic() + seconds
    query_frames: dict[Any, bool] = {}

    def check() -> None:
        if monotonic() >= deadline:
            raise TimeoutError(f"Query exceeded {seconds:g} seconds.")

    def guard(frame: Any, event: str, arg: Any) -> Any:
        earlier = previous(frame, event, arg) if previous is not None else None
        watched = frame.f_code.co_filename == "<glyph-snapshot>"
        previous_opcodes = frame.f_trace_opcodes
        if watched:
            previous_opcodes = query_frames.setdefault(frame, previous_opcodes)
            frame.f_trace_opcodes = (
                True  # Single-line loops can have no further line events.
            )
            check()

        def local_trace(frame: Any, event: str, arg: Any) -> Any:
            nonlocal earlier
            if earlier is not None and (event != "opcode" or previous_opcodes):
                earlier = earlier(frame, event, arg)
            if watched:
                frame.f_trace_opcodes = True
                check()
            return local_trace

        return local_trace

    output = StringIO()
    try:
        sys.settrace(guard)
        with redirect_stdout(output):
            try:
                compiled = compile(source, "<glyph-snapshot>", "eval")
            except SyntaxError:
                exec(compile(source, "<glyph-snapshot>", "exec"), namespace)  # noqa: S102 - trusted console
                result = "" if output.tell() else "Statement complete."
            else:
                value = eval(compiled, namespace)
                result = "" if value is None and output.tell() else repr(value)
            check()
            return output.getvalue() + result
    finally:
        try:
            for frame, flag in query_frames.items():
                frame.f_trace_opcodes = flag
        finally:
            sys.settrace(previous)
            query_frames.clear()


_PANELS: list[Any] = []


def show(qt: Any, parent: Any) -> Any:
    """Open the retained console; ``parent`` stays for the original signature."""
    from fontlab_python_lessons.script_window import show_window
    from fly.ap.qt.properties import value
    from fly.ap.ui import FlyWidget, set_help

    gui = qt.QtGui

    class Panel(FlyWidget):
        """A query line over a captured snapshot, and its result."""

        big = True

        def build(self) -> None:
            page = self.add_page("Console")
            self.query_namespace: Any = None
            self.deadline_control = gui.QDoubleSpinBox(page.widget)
            self.deadline_control.setRange(0.01, 60.0)
            self.deadline_control.setValue(5.0)
            page.process_row(
                "Query deadline (s)",
                self.deadline_control,
                "A query stops after this time. It stops Python code only.",
            )
            self.query_entry = gui.QLineEdit(page.widget)
            self.query_entry.setText("len(glyphs)")
            set_help(self.query_entry, "Query", "Python over glyphs: name, unicode, modified.")
            self.connect(self.query_entry.returnPressed, self.run_query)
            page.process.addWidget(self.query_entry)
            self.output_box = gui.QPlainTextEdit(page.widget)
            self.output_box.setReadOnly(True)
            set_help(self.output_box, "Result", HELP)
            page.process.addWidget(self.output_box, 1)
            self.buttons = [
                self.button("Clear Snapshot", self.stop_query, "Drops the captured data."),
                self.button("Capture / Reset", self.capture_rows, "Reads the font again."),
                self.button("Run Trusted Python", self.run_query, "Runs the query line."),
            ]
            self.set_actions(page, more=self.buttons, primary=self.buttons[-1])
            self.set_status("Capture current-font data, then query glyphs.")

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

        def stop_owned(self) -> None:
            self.query_namespace = None

        def capture_rows(self) -> None:
            """Replace the namespace with a fresh snapshot."""
            self.stop_owned()
            self.output_box.setPlainText("")
            self.query_namespace = snapshot_namespace(
                tuple(capture_current(self.status).rows)
            )
            count = len(self.query_namespace["glyphs"])
            self.set_status(f"Ready: {count} glyphs. Capture resets variables.")

        def stop_query(self) -> None:
            self.stop_owned()
            self.output_box.setPlainText("")
            self.set_status("Snapshot cleared. Capture again before Run.")

        def run_query(self) -> None:
            """Run the line in the snapshot; errors go to the result box."""
            self.output_box.setPlainText("")
            try:
                if self.query_namespace is None:
                    raise ValueError("Capture before Run.")
                source = str(value(self.query_entry, "text"))
                seconds = float(value(self.deadline_control, "value"))
                result = evaluate(source, self.query_namespace, seconds)
            except Exception as error:  # noqa: BLE001 - trusted console boundary
                self.output_box.setPlainText(f"{type(error).__name__}: {error}")
                self.set_status("Query failed. Correct the input or adjust its deadline.")
                return
            self.output_box.setPlainText(result)
            self.set_status("Result from the captured snapshot. Capture after font edits.")

        def close(self) -> None:
            self.query_namespace = None
            super().close()
            if self in _PANELS:
                _PANELS.remove(self)

    panel = Panel(TITLE, package=lambda: True)  # the script checks the font itself
    _PANELS.append(panel)
    show_window(panel)
    return panel


def main() -> None:
    """Resolve the running FontLab window lazily; never create an application."""
    from fly import fl, qt

    try:
        show(qt, fl.MainWindow())
    except (ValueError, RuntimeError, TimeoutError, AttributeError) as error:
        print(f"{TITLE}: {error}")


if __name__ == "__main__":
    main()
