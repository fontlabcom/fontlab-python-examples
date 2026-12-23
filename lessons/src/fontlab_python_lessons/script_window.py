# this_file: lessons/src/fontlab_python_lessons/script_window.py
# SPDX-License-Identifier: Apache-2.0
"""Float a script's Fly window; ``show_window`` opens it.

What: keeps the window alive under a key, closes the window that an earlier run
of the same script left open, and releases a window that cannot be shown.
Why: a script module is new at each run, so it cannot remember its own window.
Used by the script windows and ``draft_window``.
"""

import sys
from typing import Any


def show_window(window: Any, key: str | None = None) -> Any:
    """Show ``window`` and return it; with ``key``, one window at a time."""
    from fly.ap.ui import FlyPalette

    registry = sys.__dict__.setdefault("_fontlab_samples", {})
    try:
        if key is not None:
            old = registry.get(key)
            if old is not None and old is not window:
                old.close()  # a refusal (unsaved work) keeps the old window
            registry[key] = window
        FlyPalette(window).show()
    except BaseException:
        if key is not None and registry.get(key) is window:
            registry.pop(key)
        window.close()
        raise
    return window


def show_task(dialog_type: Any, key: str, title: str, **route: Any) -> Any:
    """Host one App task dialog in the shared Fly window, replacing this key's last one.

    The dialog keeps its guards and writes; the window takes its Close, Reload and
    Apply buttons. ``route`` names the dialog methods: ``refresh``, ``preview``, ``apply``.
    """
    from fontlabapp.fontui import identity_tools

    registry = sys.__dict__.setdefault("_fontlab_samples", {})
    old = registry.pop(key + ".window", None)
    if old is not None:
        old.close()
    made: list[Any] = []

    def build(parent: Any) -> Any:
        made.append(dialog_type(parent))
        return made[-1]

    shell = identity_tools.show(title, [identity_tools.Route(title, build, **route)], check_font=True)
    dialog = made[-1]
    registry[key], registry[key + ".window"] = dialog, shell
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
