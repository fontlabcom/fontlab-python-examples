# this_file: Scripts/Widgets/Script Icon Browser.py
# SPDX-License-Identifier: Apache-2.0
# historical source: rescued/part3/pyqt-official-ports/ports/widgets/pyqt-official/icons-505d60a757bbc177.py
# historical source sha256: cc6a383aa61e4cd0cce357e12e275ff643bd866ad3e1695254d3216d9ed104b7
# historical source: rescued/part2/ports/widgets/pyqt-official/icons-505d60a757bbc177.py
# historical source sha256: 68749115c6766e274fc7114a18ab9ef26a1cd0434241b6abab5ddb6eeed00010
"""What: Browse the standard icons supplied by FontLab's current Qt style.
How: Enumerate QStyle SP_ constants, filter their names and show each icon
beside its enum name. A selected row produces pasteable PythonQt code.
Why: Use icons already supplied by the host instead of bundling image assets.
Usage: Filter by a name such as Dialog or Dir. Press Refresh or Return, then select an icon.
Copy the code below into a FontLab script. These are Qt standard icons;
FontLab's private resource icons are outside this browser.
Benefit: Build consistent script panels without external icon dependencies.

Setup: FontLab 9, Python 3.11, Fly and fontlabapp. Modeless, read-only tool.
App owns panel lifetime, signals and completion.
Independent rewrite of the Qt Icons example idea (Riverbank Computing, Nokia).
Based on the author's own FontLab sample, Apache-2.0.
Idea only; no upstream code or assets included.
"""

from typing import Any

TITLE = "Script Icon Browser"


def icon_names(style_type: type, query: str) -> tuple[str, ...]:
    """List enum names only. Never read arbitrary native object properties."""
    return tuple(
        name
        for name in sorted(dir(style_type))
        if name.startswith("SP_")
        and name != "SP_CustomBase"
        and query.casefold() in name.casefold()
    )


def main() -> Any:
    """Open the icon browser."""
    from fontlab_python_lessons.script_window import show_window
    from fly import qt
    from fly.ap.ui import FlyWidget, set_help
    from fly.ap.qt.properties import value

    g = qt.QtGui

    class Window(FlyWidget):
        """Filter the host-style icons and get the code for one of them."""

        big = True

        def build(self) -> None:
            page = self.add_page("Icons")
            self.enum_names: tuple[str, ...] = ()
            self.filter_text = page.process_row(
                "Name contains", g.QLineEdit(), "Part of an icon name, such as Dir."
            )
            self.icons = g.QListWidget()
            set_help(self.icons, "Icons", "Click an icon to get its code.")
            self.output = g.QPlainTextEdit()
            self.output.setReadOnly(True)
            set_help(self.output, "Code", "Code for a panel method; select and copy it.")
            page.process.addWidget(self.icons, 3)
            page.process.addWidget(self.output, 1)
            self.connect(self.icons.currentRowChanged, lambda row: self.select_icon(int(row)))
            self.connect(self.filter_text.returnPressed, self.preview_icons)
            self.set_actions(page, refresh=self.preview_icons, primary="refresh")
            self.preview_icons()

        def preview_icons(self) -> None:
            """List the icons that match the filter."""
            self.output.setPlainText("")
            self.icons.clear()
            self.enum_names = icon_names(g.QStyle, str(value(self.filter_text, "text")))
            style = self.widget.style()
            for name in self.enum_names:
                item = g.QListWidgetItem(name)
                item.setIcon(style.standardIcon(getattr(g.QStyle, name)))
                self.icons.addItem(item)
            self.set_status(f"{len(self.enum_names)} standard icons. Select a row to get code.")

        def select_icon(self, row: int) -> None:
            self.output.setPlainText("")
            if 0 <= row < len(self.enum_names):
                self.output.setPlainText(
                    "# Inside a FontLab panel method; self is the panel.\n"
                    "from fly import qt\n"
                    f"icon = self.style().standardIcon(qt.QtGui.QStyle.{self.enum_names[row]})\n"
                )
                self.set_status("Icon code ready. Select text and Copy.")

    window = Window(TITLE, package=lambda: True)  # no font is needed to open it
    show_window(window, "widgets_script_icon_browser")
    return window


if __name__ == "__main__":
    main()
