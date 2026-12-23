# this_file: lessons/src/fontlab_python_lessons/_hosting.py
# SPDX-License-Identifier: Apache-2.0
"""A Fly layout inside a window that a lesson already owns.

What: ``host_fly`` fills a window with one ``FlyWidget``; ``open_fly`` gives the
window its first size and place. Why: ``FlyPalette`` makes the ``FlyWidget`` the
window, but the registry and the close rules of the lessons belong to their own
window. Used by ``demo_window`` and ``_dialog``. App has no public call for this yet.
"""

from typing import Any


def host_fly(window: Any, title: str, preview: str | None = None, *, big: bool = False) -> Any:
    """Fill ``window`` with an empty ``FlyWidget``; it needs no font. Close closes ``window``."""
    from fly.ap.ui import FlyWidget
    from PythonQt import QtGui

    fly = FlyWidget(title, preview, parent=window)
    fly.big = big
    layout = window.layout() or QtGui.QVBoxLayout(window)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.addWidget(fly.widget, 1)
    fly.on_close = window.close
    return fly


def open_fly(fly: Any, window: Any) -> None:
    """First size and position of a hosted ``fly``; call it once ``window`` is shown."""
    from fly.ap.fontui import fly_windows as windows

    area = windows.available_geometry(windows._main_window())
    windows._fit(fly, window, area)
    windows._keep_on_screen(window, area, center=True)
    windows._split(fly)
