# this_file: lessons/src/fontlab_python_lessons/script_window.py
# SPDX-License-Identifier: Apache-2.0
"""Float a script's Fly window; ``show_window`` opens it.

What: keeps the window alive under a key, closes the window that an earlier run
of the same script left open, and releases a window that cannot be shown.
Why: a script module is new at each run, so it cannot remember its own window.
Used by the script windows and ``draft_window``.
"""

import sys
from contextlib import suppress
from typing import Any


def close_window(key: str) -> None:
    """Close the window of an earlier run; one that refuses (unsaved work) stays known."""
    registry = sys.__dict__.setdefault("_fontlab_samples", {})
    old = registry.get(key)
    if old is not None:
        old.close()
        registry.pop(key, None)


def show_window(window: Any, key: str | None = None) -> Any:
    """Show ``window`` and return it; with ``key``, one window at a time.

    Escape closes the window. A closed window is forgotten.
    """
    from fly.ap.ui import FlyPalette

    registry = sys.__dict__.setdefault("_fontlab_samples", {})
    try:
        if key is not None:
            if registry.get(key) is not window:
                close_window(key)
            registry[key] = window
            window.on_closed = lambda: _forget(key, window)
        FlyPalette(window, escape=True).show()
    except BaseException:
        with suppress(Exception):  # the first error matters; a refused window stays known
            window.close()
        raise
    return window


def _forget(key: str, window: Any) -> None:
    registry = sys.__dict__.get("_fontlab_samples", {})
    if registry.get(key) is window:
        registry.pop(key)


def show_task(dialog_type: Any, key: str, title: str, **route: Any) -> Any:
    """Host one App task dialog in the shared Fly window, replacing this key's last one.

    The dialog keeps its guards and writes; the window takes its Close, Reload and
    Apply buttons. ``route`` names the dialog methods: ``refresh``, ``preview``, ``apply``.
    """
    from fontlabapp.fontui import identity_tools

    registry = sys.__dict__.setdefault("_fontlab_samples", {})
    close_window(key + ".window")
    made: list[Any] = []

    def build(parent: Any) -> Any:
        made.append(dialog_type(parent))
        return made[-1]

    shell = identity_tools.show(title, [identity_tools.Route(title, build, **route)], check_font=True)
    dialog = made[-1]
    registry[key], registry[key + ".window"] = dialog, shell

    def closed() -> None:
        _forget(key, dialog)
        _forget(key + ".window", shell)

    shell.on_closed = closed
    label = getattr(dialog, "status", None)
    if label is not None:
        _status_to_bar(dialog, label, shell.route_panels[0].say)
    return shell


def _status_to_bar(dialog: Any, label: Any, say: Any) -> None:
    """Show the dialog's own status text in the window's bar instead of its label."""
    from fontlabapp.fontui.dialog_page import StatusText

    dialog.status = StatusText(dialog)
    dialog.status.hide()
    label.hide()
    dialog.status.on_text = say
    text = label.text
    dialog.status.setText(text() if callable(text) else text)
