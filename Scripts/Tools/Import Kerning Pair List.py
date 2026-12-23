# this_file: Scripts/Tools/Import Kerning Pair List.py
# SPDX-License-Identifier: Apache-2.0
"""What: Import many current-master kerning pairs from a pasted text list.
How: Read left right value lines; # begins a comment. Preview every row before
Apply. Decimal values round half away from zero to whole units. Invalid rows
block the entire batch. Duplicate pair lines require correction.
Why: A pair list can carry different values for many glyph and class pairs.
Usage: Open a font, paste the list, press Preview and inspect the table. Press
Apply for one Undo step. Edit the list and Preview again for another batch.
Benefit: Transfer measured pairs without creating glyphs or kerning classes.

@class names must already exist on the correct side of the current master's
kerning. Glyphs with automatic layers, including members of a named class,
are refused by the shared FontLab editing rules. Apply checks the font,
master, text and complete kerning snapshot again. Native read-back verifies
the written batch. Keep the panel open for repeated imports.
Setup: FontLab 9, Python 3.11, Fly and App>=0.2.150.dev0.

Based on the author's own FontLab sample, Apache-2.0.
Source: recipe.py (Kerning Pairs from Text).
"""

from __future__ import annotations

import math
from typing import Any

TITLE = "Import Kerning Pair List"
_PANELS: list[Any] = []


def parse_pairs(text: str) -> list[dict[str, Any]]:
    """Parse every non-comment row, retaining line numbers and row errors."""
    if any(char in text for char in ("\0", "\u00a0", "\u2028", "\u2029")):
        raise ValueError("Text contains characters that Qt cannot preserve.")
    rows: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    for line, source in enumerate(text.splitlines(), 1):
        content = source.split("#", 1)[0].strip()
        if not content:
            continue
        parts = content.split()
        row: dict[str, Any] = {
            "line": line,
            "left": "",
            "right": "",
            "value": None,
            "error": "",
        }
        try:
            if len(parts) != 3:
                raise ValueError("Expected left right value.")
            row["left"], row["right"] = parts[:2]
            value = float(parts[2])
            if not math.isfinite(value):
                raise ValueError("Value must be finite.")
            if abs(value) > 32767:
                raise ValueError("Value exceeds the pair-list range of +/-32767.")
            row["value"] = int(math.copysign(math.floor(abs(value) + 0.5), value))
            pair = (row["left"], row["right"])
            if pair in seen:
                raise ValueError("Repeated pair; keep one value per pair.")
            seen.add(pair)
        except ValueError as error:
            row["error"] = str(error)
        rows.append(row)
    return rows


def validate_row(
    package: Any,
    master: str,
    row: dict[str, Any],
    snapshot: Any,
    facts: Any,
    batch: Any,
    history: Any,
) -> None:
    """Use public App class-side, glyph-existence and auto-layer policies."""
    if row["error"]:
        raise ValueError(row["error"])
    pair = (row["left"], row["right"])
    groups = snapshot.groups[master]
    batch.validate_pair(package, master, pair, groups=groups)
    for side in pair:
        members = groups[side[1:]][0] if side.startswith("@") else (side,)
        for name in members:
            reason = history.refusal(facts, name, "metadata")
            if reason:
                raise ValueError(f"{name}: {reason}")


def prepare_pairs(text: str) -> dict[str, Any]:
    """Bind a complete row preview to current font, master and kerning values."""
    import fly.ap.core.history.glyphs as history  # noqa: PLR0402 - preserve module imports
    import fly.ap.kerning.batch as batch
    import fly.ap.core.scripting as scripting  # noqa: PLR0402 - preserve module imports

    package = scripting.current_package()
    if package is None:
        raise ValueError("Open a font first.")
    master = str(package.master)
    snapshot = batch.snapshot_kerning(package)
    facts = history.scan_auto_facts(package)
    rows = parse_pairs(text)
    for row in rows:
        try:
            validate_row(package, master, row, snapshot, facts, batch, history)
        except ValueError as error:
            row["error"] = str(error)
        row["current"] = snapshot.pairs[master].get((row["left"], row["right"]))
    batch.ensure_snapshot(package, snapshot)
    if str(package.master) != master:
        raise ValueError("Current master changed; Preview again.")
    return {
        "package_id": int(package.id),
        "master": master,
        "snapshot": snapshot,
        "rows": rows,
        "text": text,
    }


def apply_pairs(plan: dict[str, Any], text: str) -> bool:
    """Revalidate the displayed batch, then use the shared native kerning writer.

    This is the same checkpoint and read-back path as Scriptmix Pairs From
    Text. It never notifies glyphs or layers and never creates a glyph.
    """
    import fly.ap.core.history.glyphs as history  # noqa: PLR0402 - preserve module imports
    import fly.ap.kerning.batch as batch
    import fly.ap.core.scripting as scripting  # noqa: PLR0402 - preserve module imports

    if text != plan["text"]:
        raise ValueError("Text changed; Preview again.")
    rows = plan["rows"]
    if not rows or any(row["error"] for row in rows):
        raise ValueError("Correct the rows and Preview before Apply.")
    package = scripting.current_package(plan["package_id"])
    if package is None or str(package.master) != plan["master"]:
        raise ValueError("Current font or master changed; Preview again.")
    batch.ensure_snapshot(package, plan["snapshot"])
    facts = history.scan_auto_facts(package)
    for row in rows:
        validate_row(
            package, plan["master"], row, plan["snapshot"], facts, batch, history
        )
    edits = {
        plan["master"]: {(row["left"], row["right"]): row["value"] for row in rows}
    }
    return batch.write_kerning(package, edits, TITLE, expected=plan["snapshot"])


def show(qt: Any, parent: Any) -> Any:
    """Open the retained import window; ``parent`` stays for the original signature."""
    from fontlab_python_lessons.script_window import show_window
    from fly.ap.qt.properties import value
    from fly.ap.ui import FlyWidget, set_help

    gui = qt.QtGui

    class Panel(FlyWidget):
        """The pasted list, its checked plan and one guarded Apply."""

        big = True

        def build(self) -> None:
            page = self.add_page("Import")
            self.plan_data: dict[str, Any] | None = None
            self.input_field = gui.QPlainTextEdit(page.widget)
            self.input_field.setPlaceholderText("left right value")
            set_help(
                self.input_field,
                "Pair list",
                "One pair a line: left glyph, right glyph, value. # begins a comment.",
            )
            page.process.addWidget(self.input_field, 1)
            self.preview_table = gui.QTableWidget(page.widget)
            self.preview_table.setColumnCount(6)
            self.preview_table.setHorizontalHeaderLabels(
                ["Line", "Left", "Right", "Explicit now", "Requested", "Result"]
            )
            self.preview_table.setEditTriggers(gui.QAbstractItemView.NoEditTriggers)
            self.preview_table.setAlternatingRowColors(True)
            self.preview_table.horizontalHeader().setStretchLastSection(True)
            set_help(self.preview_table, "Plan", "What Apply will write, line by line.")
            page.process.addWidget(self.preview_table, 2)
            self.connect(self.input_field.textChanged, self.invalidate_preview)
            self.set_actions(
                page,
                preview=self.preview_pairs,
                apply=self.apply_list,
                ready=self.ready,
                apply_label="Apply",
                primary="preview",
            )
            self.set_status("Paste left right value lines. # begins a comment.")

        def ready(self) -> bool:
            rows = [] if self.plan_data is None else self.plan_data["rows"]
            return bool(rows) and not any(row["error"] for row in rows)

        def invalidate_preview(self) -> None:
            self.plan_data = None
            self.preview_table.setRowCount(0)
            self.update_actions()

        def preview_pairs(self) -> None:
            """Check every line against the current font; nothing is written."""
            self.invalidate_preview()
            try:
                plan = prepare_pairs(str(value(self.input_field, "plainText")))
                self.preview_table.setRowCount(len(plan["rows"]))
                for index, row in enumerate(plan["rows"]):
                    values = [
                        row["line"],
                        row["left"],
                        row["right"],
                        row["current"] if row["current"] is not None else "Absent",
                        row["value"] if row["value"] is not None else "",
                        row["error"] or "Ready",
                    ]
                    for column, cell in enumerate(values):
                        self.preview_table.setItem(
                            index, column, gui.QTableWidgetItem(str(cell))
                        )
                self.plan_data = plan
                self.set_status(
                    f"{plan['master']}: {len(plan['rows'])} rows. "
                    + ("Ready to Apply." if self.ready() else "Correct invalid rows; Preview again.")
                )
            except (ValueError, RuntimeError, TimeoutError) as error:
                self.invalidate_preview()
                self.set_status(str(error))

        def apply_list(self) -> None:
            """Write the accepted plan once; a new Preview is needed afterwards."""
            try:
                if self.plan_data is None:
                    raise ValueError("Preview the pair list first.")
                changed = apply_pairs(
                    self.plan_data, str(value(self.input_field, "plainText"))
                )
                self.set_status(
                    "Pairs applied and read back." if changed else "No pair values changed."
                )
            except (ValueError, RuntimeError, TimeoutError) as error:
                self.set_status(str(error))
            finally:
                self.plan_data = None

        def close(self) -> None:
            self.plan_data = None
            super().close()
            if self in _PANELS:
                _PANELS.remove(self)

    panel = Panel(TITLE, package=lambda: True)  # the script checks the font itself
    _PANELS.append(panel)
    show_window(panel)
    return panel


def main() -> None:
    """Use the host application without creating another Qt event loop."""
    from fly import fl, qt

    try:
        show(qt, fl.MainWindow())
    except (ValueError, RuntimeError, TimeoutError) as error:
        print(f"{TITLE}: {error}")


if __name__ == "__main__":
    main()
