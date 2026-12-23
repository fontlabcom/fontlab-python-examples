# this_file: Scripts/Tools/FontLab Qt Slot Reference.py
# SPDX-License-Identifier: Apache-2.0
# historical source: rescued/part2/ports/insights/compiled-slot-exposure.py
# historical source sha256: e81955446fce469142051973c7c630cac6d44b88aa46ee1ea5aa8cd5e8805108
"""Read live FontLab widget signals and slots for a scripting reference.

What: Select the main window, the focused widget captured when this panel opens,
or a widget from the main window's direct children. List signals and slots with
signatures, plus fixed PythonQt rules for safe callback wiring.
How: Use direct native accessors. Disable Python GC while converting the one
children list; do not traverse the widget tree or read arbitrary property values.
Read only Qt metadata. If method enumeration is absent, report that limitation
and keep the PythonQt rules visible. No discovered method is invoked.
Why: Inspect the compiled interface before writing a FontLab callback.
Usage: Focus the target widget before running this script. Choose an object,
then Read Reference and copy the JSON. Run again to refresh the object choices.
Destroyed targets are refused. No document is needed and no font is changed.
Benefit: Keep exact signal/slot signatures beside practical PythonQt rules.
A Qt declaration does not prove PythonQt can call every listed overload.
Setup: FontLab 9, Python 3.11, Fly and App draft_signals/qt_properties.
Independent rewrite of compiled-slot-exposure.
Based on the author's own FontLab sample, Apache-2.0.
No original source body is redistributed.
"""

import gc
import json
from typing import Any

TITLE = "FontLab Qt Slot Reference"
HELP = "Choose a live widget. Read signals, slots and PythonQt rules; copy JSON with Cmd+C."


PYTHONQT_RULES = (
    "Widgets live in PythonQt.QtGui; PythonQt has no QtWidgets module.",
    "Signals pass all their arguments to native slots. Wrap the native slot in a lambda that accepts those arguments.",
    "In the ported calculator, sender() was observed to return None in PythonQt slots. Bind the emitting widget explicitly.",
    "QProcess.finished.connect binds the deprecated finished(int) overload.",
    "PythonQt enum arguments required explicit value classes for setEasingCurve, for example QEasingCurve(QEasingCurve.OutElastic), and for QDialogButtonBox flags; plain integer flags selected its Orientation overload.",
    "Never apply unary minus to a Qt wrapper. Negate its numeric components instead.",
    "Disconnect every signal the script connected before deleteLater or close; deleting a widget with children still holding Python slot targets crashed FontLab.",
    "Direct native-slot and Python bound-method connections on the same receiver can crash FontLab during disconnect. Wrap native slots in lambdas.",
    "Read QByteArray payloads with data(); bytes(wrapper) raises in PythonQt.",
)


def object_choices(gui: Any, owner: Any) -> list[tuple[str, Any]]:
    """Capture direct targets with GC paused during native-list conversion only."""
    if owner is None:
        raise ValueError("FontLab's main window is required.")
    targets = [
        ("Main window", owner),
        ("Focused widget at panel open", gui.QApplication.focusWidget()),
    ]
    was_enabled = gc.isenabled()
    gc.disable()
    try:
        for index, child in enumerate(owner.children()):
            if child.isWidgetType():
                label = f"Direct child {index}: {child.metaObject().className()}"
                targets.append((label, child))
    finally:
        if was_enabled:
            gc.enable()
    return targets


def slot_report(owner: Any, method_kinds: Any) -> str:
    """Read only declared signals/slots; give a usable fallback on older bindings."""
    if owner is None:
        raise ValueError(
            "The selected widget is absent or destroyed. Run the tool again."
        )
    result = {
        "class": "",
        "signals": [],
        "slots": [],
        "invoked": False,
        "availability": "available",
        "PythonQt rules": PYTHONQT_RULES,
    }
    try:
        meta = owner.metaObject()
        result["class"] = str(meta.className())
        groups = {method_kinds.Signal: "signals", method_kinds.Slot: "slots"}
        for index in range(meta.methodCount()):
            method = meta.method(index)
            group = groups.get(method.methodType())
            if group is not None:
                payload = method.methodSignature().data()
                signature = (
                    payload.decode("utf-8")
                    if isinstance(payload, bytes)
                    else str(payload)
                )
                result[group].append(signature)
        for group in ("signals", "slots"):
            result[group] = sorted(set(result[group]))
    except (AttributeError, TypeError, RuntimeError, ValueError) as error:
        result.update(
            signals=[],
            slots=[],
            availability="not available on this build",
            detail=f"{type(error).__name__}: {error}",
        )
    return json.dumps(result, ensure_ascii=True, indent=2)


_PANELS: list[Any] = []


def show(qt: Any, parent: Any) -> Any:
    """Open the retained reference window for ``parent`` and its direct widgets."""
    from fontlab_python_lessons.script_window import show_window
    import fly.ap.core.signals.scope as signals
    from fly.ap.qt.properties import value
    from fly.ap.ui import FlyWidget, set_help

    gui, core = qt.QtGui, qt.QtCore

    class Panel(FlyWidget):
        """A widget picker and the report of its signals and slots."""

        big = True

        def build(self) -> None:
            page = self.add_page("Reference")
            self.targets = [target for _, target in choices]
            self.target_scopes: list[Any] = []
            self.target_picker = page.add_row(
                page.process,
                "Widget",
                gui.QComboBox(page.widget),
                "The live widget to read: the parent window or one directly inside it.",
            )
            for index, (label, target) in enumerate(choices):
                self.target_picker.addItem(label)
                self.target_scopes.append(
                    signals.Scope(lambda error: self.set_status(str(error)))
                )
                if target is not None:
                    self.target_scopes[index].connect(
                        target.destroyed,
                        lambda *args, index=index: self.forget_target(index),
                    )
            self.output_box = gui.QPlainTextEdit(page.widget)
            self.output_box.setReadOnly(True)
            set_help(self.output_box, "Report", HELP)
            page.process.addWidget(self.output_box, 1)
            self.read = gui.QPushButton("Read Reference", self.widget)
            set_help(self.read, "Read Reference", "Lists the chosen widget's signals.")
            self.connect(self.read.clicked, lambda *args: self.read_slots())
            self.set_actions(page, more=[self.read], primary=self.read)
            self.output_box.setPlainText(
                json.dumps({"PythonQt rules": PYTHONQT_RULES}, indent=2)
            )
            self.set_status(HELP)

        def forget_target(self, index: int) -> None:
            """Clear a destroyed native pointer without calling any of its members."""
            self.targets[index] = None
            self.target_scopes[index].finish(destroyed=True)

        def read_slots(self) -> None:
            """Read the selected target; missing metadata leaves the rules visible."""
            self.output_box.setPlainText(
                json.dumps({"PythonQt rules": PYTHONQT_RULES}, indent=2)
            )
            try:
                index = int(value(self.target_picker, "currentIndex"))
                if not 0 <= index < len(self.targets):
                    raise ValueError("Choose an available widget.")
                report = slot_report(
                    self.targets[index], getattr(core, "QMetaMethod", None)
                )
                self.output_box.setPlainText(report)
                self.set_status(json.loads(report)["availability"])
            except (ValueError, RuntimeError, TypeError) as error:
                self.set_status(str(error))

        def close(self) -> None:
            if not all([scope.finish() for scope in getattr(self, "target_scopes", [])]):
                raise RuntimeError("A widget signal is still connected; close again.")
            super().close()
            if self in _PANELS:
                _PANELS.remove(self)

    choices = object_choices(gui, parent)
    panel = Panel(TITLE, package=lambda: True)  # needs no font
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
