# this_file: lessons/src/fontlab_python_lessons/demo_window.py
# SPDX-License-Identifier: Apache-2.0
"""The Fly window around a widget demo; ``qt_demos.launch`` opens it.

What: the demo builds its own widget as before. This module then puts the parts
that the builder named with ``qt_demos.fly_layout`` where every script has them:
the picture above, the controls below, the main buttons and the messages in the
action bar. The rest of the demo stays as it was built.
"""

from typing import Any

from fly.ap.fontui.hosting import host_fly, open_fly
from fly.ap.qt.help import set_help
from fly.ap.qt.properties import value
from PythonQt import QtCore, QtGui

from .qt_demos import FlyLayout

QUIT_KEYS = ("quit", "Quit")  # the action bar has Close
CONTROLS = (
    "QAbstractButton", "QComboBox", "QLineEdit", "QAbstractSpinBox", "QAbstractSlider",
    "QAbstractItemView", "QPlainTextEdit", "QTextEdit",
)


def summary(build: Any) -> str:
    """What the demo shows: the first paragraph of the builder's or the script's docstring."""
    text = build.__doc__ or getattr(build, "__globals__", {}).get("__doc__") or ""
    return " ".join(text.strip().split("\n\n")[0].split())


class DemoWindow(QtGui.QWidget):
    """Own one demo handle and its Fly layout until Close; the registry holds this window."""

    def __init__(self, parent: Any, build: Any, title: str, qt: Any) -> None:
        QtGui.QWidget.__init__(self, parent, QtCore.Qt.Window)
        self.setWindowTitle(title)
        self.setAttribute(QtCore.Qt.WA_QuitOnClose, False)
        self.finishing = False
        self.fly: Any = None
        self.picture: Any = None
        self.rest: Any = None  # the empty space below controls that cannot grow
        self.scale = 1.0  # of the scene, as this window last set it
        self.handle = build(qt)
        try:
            self.plan = getattr(build, "fly_layout", None) or FlyLayout()
            if self._frameless():
                self._keep_shape()
            else:
                self._fill(title, summary(build))
        except BaseException:
            self.finishing = True
            self.handle.close()
            self.deleteLater()
            raise
        self.handle.after_close.append(self._demo_closed)
        if self.fly is not None:
            self.handle.say = self.fly.set_status
            self.handle.connect_old(
                self.fly.splitter, "splitterMoved(int,int)", lambda *_: self._fit_scene()
            )

    # --- the layout --------------------------------------------------------------------
    def _frameless(self) -> bool:
        return bool(self.handle.widget.windowFlags() & QtCore.Qt.FramelessWindowHint)

    def _keep_shape(self) -> None:
        """A demo of a frameless window is the window itself: no Fly layout around it."""
        self.setWindowFlags(self.windowFlags() | QtCore.Qt.FramelessWindowHint)
        self.handle.widget.setParent(self)
        self.handle.widget.clearMask()
        QtGui.QVBoxLayout(self).addWidget(self.handle.widget)
        self.resize(400, 400)

    def _fill(self, title: str, text: str) -> None:
        plan = self.plan
        self.fly = fly = host_fly(self, title, "glyph" if plan.picture else None, big=False)
        self.page = page = fly.add_page(title)
        if text:
            note = QtGui.QLabel(text, page.widget)
            note.setWordWrap(True)
            page.process.addWidget(note)
        content = self.handle.widget
        page.process.addWidget(content, 1)
        if content.inherits("QMainWindow"):
            fly.set_status("")  # it has a status bar of its own
            content.installEventFilter(self)
        if content.layout() is not None and not content.inherits("QMainWindow"):
            content.layout().setContentsMargins(0, 0, 0, 0)
        if plan.picture:
            fly.preview_height = plan.height
            self.picture = self.find(plan.picture)
            if self.picture.inherits("QLabel"):
                self.picture.setAlignment(QtCore.Qt.AlignCenter)
            fly.set_preview(self.picture)
        for keys in plan.rows:
            self._row(keys)
        self._bar()
        for key in QUIT_KEYS:
            if key in self.handle.controls:
                self.handle.controls[key].hide()
        self._settle(content)
        self._explain(title, text)

    def find(self, key: str) -> Any:
        """The control that the builder kept as ``key``, or the button with that text."""
        if key in self.handle.controls:
            return self.handle.controls[key]
        for button in self.fly.widget.findChildren(QtGui.QAbstractButton):
            if str(value(button, "text")) == key:
                return button
        raise KeyError(f"The demo has no control named {key!r}")

    def _row(self, keys: tuple[str, ...]) -> None:
        """Put ``keys`` side by side where the first of them is now, each with its caption."""
        widgets = [self.find(key) for key in keys]
        root = self.handle.widget.layout()
        holder = None if root is None else _holder(root, widgets[0])
        row = QtGui.QHBoxLayout()
        if holder is not None and holder.inherits("QBoxLayout"):
            holder.insertLayout(holder.indexOf(widgets[0]), row)
        else:
            self.page.process.addLayout(row)
        wide = False
        for key, widget in zip(keys, widgets, strict=True):
            inner = None if root is None else _holder(root, widget)
            if inner is not None:
                inner.removeWidget(widget)
            caption = self.plan.captions.get(key)
            if caption:
                label = QtGui.QLabel(caption, self.handle.widget)
                label.setBuddy(widget)
                widget.setAccessibleName(caption)
                row.addWidget(label)
            grows = widget.inherits("QLineEdit") or widget.inherits("QSlider")
            wide = wide or grows
            row.addWidget(widget, 1 if grows else 0)
        if not wide:
            row.addStretch(1)

    def _bar(self) -> None:
        """Messages and main buttons of the demo go to the action bar."""
        fly, plan = self.fly, self.plan
        if plan.message:
            label = self.find(plan.message)
            label.setWordWrap(True)
            label.setAccessibleName("Status")
            place = fly.action_bar.indexOf(fly.status)
            fly.action_bar.removeWidget(fly.status)
            fly.status.hide()
            fly.action_bar.insertWidget(place, label, 1)
            fly.status = label
        primary = self.find(plan.primary) if plan.primary else None
        fly.set_actions(
            self.page, more=[self.find(key) for key in plan.actions], primary=primary
        )

    def _settle(self, content: Any) -> None:
        """Controls that cannot grow stay together at the top; an emptied demo leaves no gap."""
        area = self.page.process
        left = [c for c in content.children() if c.inherits("QWidget") and not value(c, "isHidden")]
        if self.plan.picture and content.layout() is not None and not left:
            content.hide()
        item = area.itemAt(area.indexOf(content))
        if not int(getattr(item.expandingDirections(), "value", item.expandingDirections())) & 2:
            area.setStretchFactor(content, 0)
            area.addStretch(1)
            self.rest = area.itemAt(value(area, "count") - 1)

    def _explain(self, title: str, text: str) -> None:
        """F1 help for each control of the demo: the builder's words, else what the demo is."""
        names = {id(widget): key for key, widget in self.handle.controls.items()}
        plan, bar = self.plan, self.fly
        own = (bar.about_button, bar.sidebar, bar.refresh_button, bar.preview_button,
               bar.close_button, bar.apply_button)
        for kind in CONTROLS:
            for widget in self.fly.widget.findChildren(getattr(QtGui, kind)):
                if any(widget is one or widget == one for one in own):
                    continue
                if str(value(widget, "statusTip")):
                    continue
                key = names.get(id(widget), "")
                label = str(value(widget, "text")) if widget.inherits("QAbstractButton") else ""
                name = plan.captions.get(key) or label.replace("&", "") or key or title
                words = plan.help.get(key) or plan.help.get(label) or plan.help.get("*") or text
                if words:
                    set_help(widget, name[:1].upper() + name[1:], words)

    def eventFilter(self, watched: Any, event: Any) -> bool:
        """Keep F1 help out of the status bar of a demo that is a main window."""
        return event.type() == QtCore.QEvent.StatusTip

    # --- the window --------------------------------------------------------------------
    def open(self) -> None:
        """Fit the shown window to the demo; the picture takes the height that is left."""
        if self.fly is None:
            return
        open_fly(self.fly, self)
        self.fly.layout.activate()
        # A label that wraps asks for more height than it needs at the final width.
        spare = 0 if self.rest is None else value(self.rest, "geometry").height()
        if self.picture is None:
            self.resize(value(self, "width"), value(self, "height") - spare)
        else:
            split = self.fly.splitter
            whole = value(split, "height") - value(split, "handleWidth")
            need = value(self.fly.tabs, "sizeHint").height()
            below = min(max(need, value(self.fly.tabs, "minimumSizeHint").height()), whole // 2)
            split.setStretchFactor(1, 0)
            split.setSizes([whole - below, below])
            if self.rest is not None:
                below -= value(self.rest, "geometry").height()
                split.setSizes([whole - below, below])
            self._fit_scene()

    def resizeEvent(self, event: Any) -> None:
        QtGui.QWidget.resizeEvent(self, event)
        self._fit_scene()

    def _fit_scene(self) -> None:
        """Show the whole scene, unless the user drags or zooms the view."""
        view = self.picture
        if view is None or self.finishing or not view.inherits("QGraphicsView"):
            return
        if value(view, "dragMode") != QtGui.QGraphicsView.NoDrag:
            return
        if abs(value(view, "transform").m11() - self.scale) > 1e-6:
            return
        view.fitInView(value(view, "sceneRect"), QtCore.Qt.KeepAspectRatio)
        self.scale = value(view, "transform").m11()

    def _demo_closed(self) -> None:
        """A button inside the demo closed it; do not leave an empty window."""
        if not self.finishing:
            self.finishing = True
            self.close()

    def closeEvent(self, event: Any) -> None:
        try:
            if not self.handle.owner.closed:
                can_close = self.handle.controls.get("can_close")
                if can_close is not None and not can_close():
                    # A demo with a message label has said why by itself.
                    said = "" if self.plan.message else "Save or discard your changes first."
                    self._refuse(event, said)
                    return
                self.finishing = True
                self.handle.close()
            if self.fly is not None:
                self.fly.close()
        except Exception as error:  # noqa: BLE001 - an open demo must keep its window
            self.finishing = False
            print("Cannot close example:", error)
            self._refuse(event, f"Cannot close: {error}")
            return
        event.accept()
        self.deleteLater()

    def _refuse(self, event: Any, text: str) -> None:
        event.ignore()
        if text and self.fly is not None and not self.fly.closed:
            self.fly.set_status(text)


def _holder(layout: Any, widget: Any) -> Any:
    """The layout inside ``layout`` that holds ``widget`` itself, or None."""
    if layout.indexOf(widget) >= 0:
        return layout
    for index in range(value(layout, "count")):
        inner = layout.itemAt(index).layout()
        found = None if inner is None else _holder(inner, widget)
        if found is not None:
            return found
    return None


__all__ = ["DemoWindow", "summary"]
