# this_file: Scripts/Drawing/Glyph SVG Reference.py
# SPDX-License-Identifier: Apache-2.0
# historical source: rescued/part3/pyqt-official-ports/ports/painting/pyqt-official/svgviewer-b2d717e4d43806d2.py
# historical source sha256: d2ccb421fa24dcc962e4abda1d081a7b5a0a4615a4aef6e1a4d2c8e4490c7665
# historical source: rescued/part2/ports/painting/pyqt-official/svgviewer-b2d717e4d43806d2.py
# historical source sha256: 5e88ce4d8959a0e13df6478a7811d6f69bbaa217ecef4728bb1f3bcfd2a28105
"""What: Compare local SVG reference artwork with the current glyph outline.
How: Read the current-master outline and load the whole SVG into a native vector
scene item. Fit and center it, or keep SVG user coordinates in font units.
Draw the glyph in blue above the translucent reference. No SVG bytes are changed.
Why: Compare silhouettes without rasterizing the reference or changing the font.
Usage: Open a glyph. Enter an absolute SVG path and click Compare. Opacity
updates the loaded reference. Compare again after font changes.
Benefit: See proportion differences while designing a glyph in FontLab.
Fit mode normalizes silhouettes. Font units mode keeps SVG user coordinates:
x increases right, y increases downward, and the glyph baseline is y=0.
Neither mode checks imported font metrics.
Animated SVG is refused. Rendering uses the SVG features supported by host Qt.
Setup: FontLab 9, Python 3.11, Fly, fontlabapp and QtSvg.QGraphicsSvgItem.
Independent rewrite of the Qt svgviewer example idea (Qt/Nokia, Riverbank).
Based on the author's own FontLab sample, Apache-2.0.
No upstream code or assets copied.
"""

import math
from pathlib import Path
from time import monotonic
from typing import Any

TITLE = "Glyph SVG Reference"
KEY = "drawing_svgviewer"


def capture_outline() -> tuple[str, Any]:
    """Double-check the current context and geometry around a detached Qt path.

    Read only the current-master layer. App resolves transformed components.
    Compare raw geometry, layer and glyph ids, package ids and master before
    returning. Never read the native fgGlyph cache or notify font history.
    """
    import fly.ap.proof.inspectors.model as inspectors  # noqa: PLR0402 - Fly requires module import
    import fly.ap.contours.nodes.coordinates as coordinates
    import fly.ap.core.scripting as scripting  # noqa: PLR0402 - Fly requires module import

    deadline = monotonic() + 2.0

    def context() -> tuple[Any, Any, Any, tuple]:
        if monotonic() >= deadline:
            raise TimeoutError("Outline capture expired; Compare again.")
        package = scripting.current_package()
        if package is None:
            raise ValueError("Open a font and a glyph before Compare.")
        glyph = coordinates.current_glyph(package)
        if glyph is None:
            raise ValueError("Open a glyph before Compare.")
        layer = glyph.findLayer(str(package.master))
        if layer is None or layer.isNull:
            raise ValueError("The glyph has no current-master layer.")
        if int(glyph.package.id) != int(package.id):
            raise ValueError("The current glyph belongs to another font.")
        stamp = (
            int(package.id),
            int(package.fgId),
            str(package.master),
            int(glyph.id),
            int(layer.id),
            str(glyph.name),
        )
        return package, glyph, layer, stamp

    _, _, layer, before = context()
    source = inspectors.outline_source(layer)
    path = inspectors.outline(layer)
    _, _, current_layer, after = context()
    if before != after or source != inspectors.outline_source(current_layer):
        raise ValueError("Font, glyph, master or outline changed; Compare again.")
    if monotonic() >= deadline:
        raise TimeoutError("Outline capture expired; Compare again.")
    if path.isEmpty():
        raise ValueError("The current glyph has no drawable outline.")
    label = f"{before[5]} / {before[2]}"
    if any(
        ord(c) < 32 or c in "\u00a0\u2028\u2029" or 0xD800 <= ord(c) <= 0xDFFF
        for c in label
    ):
        raise ValueError("The glyph or master name cannot be transferred exactly.")
    return label, path


def reference_file(filename: str) -> Path:
    """Read only an explicit existing SVG file; never rewrite its payload."""
    path = Path(filename)
    if not path.is_absolute() or path.suffix.lower() != ".svg" or not path.is_file():
        raise ValueError("Enter an absolute path to an existing .svg file.")
    return path


def alignment_matrix(
    source: tuple[float, ...], target: tuple[float, ...]
) -> tuple[float, ...]:
    """Uniformly fit and center source bounds in target bounds; preserve aspect."""
    if (
        not all(math.isfinite(v) for v in (*source, *target))
        or min(*source[2:], *target[2:]) <= 0
    ):
        raise ValueError("SVG and glyph bounds must have finite positive dimensions.")
    x, y, width, height = source
    tx, ty, tw, th = target
    scale = min(tw / width, th / height)
    result = (
        scale,
        0.0,
        0.0,
        scale,
        tx + (tw - width * scale) / 2 - x * scale,
        ty + (th - height * scale) / 2 - y * scale,
    )
    if not all(math.isfinite(v) for v in result) or scale <= 0:
        raise ValueError("The SVG display scale is outside the finite range.")
    return result


def reference_matrix(
    source: tuple[float, ...],
    viewbox: tuple[float, ...],
    target: tuple[float, ...],
    font_units: bool,
) -> tuple[float, ...]:
    """Restore SVG user coordinates before optional silhouette normalization.

    Qt item bounds use the SVG's default display size. Undo that display mapping
    using the renderer viewBox, including its x/y origin. Keep y downward.
    """
    if (
        not all(math.isfinite(v) for v in (*source, *viewbox))
        or min(*source[2:], *viewbox[2:]) <= 0
    ):
        raise ValueError("SVG bounds and viewBox need finite positive dimensions.")
    x, y, width, height = source
    vx, vy, vw, vh = viewbox
    scale, _, _, _, dx, dy = (
        (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
        if font_units
        else alignment_matrix(viewbox, target)
    )
    sx, sy = vw / width, vh / height
    result = (
        sx * scale,
        0.0,
        0.0,
        sy * scale,
        (vx - x * sx) * scale + dx,
        (vy - y * sy) * scale + dy,
    )
    if not all(math.isfinite(v) for v in result):
        raise ValueError("SVG user-coordinate mapping is outside the finite range.")
    return result


def panel_type(qt: Any) -> type:
    """The window class; it needs the App window, so it is made inside FontLab."""
    from fly.ap.qt.properties import value
    from fly.ap.ui import FlyWidget, set_help

    gui, core = qt.QtGui, qt.QtCore

    class Panel(FlyWidget):
        """The current glyph in blue over a local SVG file."""

        big = True

        def __init__(self) -> None:
            super().__init__(TITLE)

        def build(self) -> None:
            page = self.add_page("Compare")
            self.reference_item = self.reference_boxes = None
            self.view_caption = ""
            self.source_entry = page.add_row(
                page.process,
                "SVG reference",
                gui.QLineEdit(page.widget),
                "An absolute path to a static SVG file.",
                stretch=True,
            )
            self.opacity_control = gui.QDoubleSpinBox(page.widget)
            self.opacity_control.setRange(0.0, 1.0)
            self.opacity_control.setDecimals(2)
            self.opacity_control.setSingleStep(0.05)
            self.opacity_control.setValue(0.35)
            page.process_row("Reference opacity", self.opacity_control, "0 hides the reference, 1 is opaque.")
            self.mode_choice = page.process_row(
                "Alignment",
                gui.QComboBox(page.widget),
                "Fit Silhouette scales the file to the glyph. Font Units reads one SVG unit as one font unit, baseline at y=0.",
            )
            self.mode_choice.addItems(["Fit Silhouette", "Font Units"])
            self.connect(self.opacity_control.valueChanged, lambda *args: self.change_opacity())
            self.connect(self.mode_choice.currentIndexChanged, lambda *args: self.reposition_reference())
            self.canvas = gui.QGraphicsScene(page.widget)
            self.viewer = gui.QGraphicsView(self.canvas, page.widget)
            set_help(self.viewer, "Drawing", "The current glyph, in blue, over the reference.")
            self.preview_height = 340
            self.set_preview(self.viewer)  # the drawing takes the preview place
            self.preview_box.show()
            page.process.addStretch(1)
            compare = gui.QPushButton("Compare", self.widget)
            set_help(compare, "Compare", "Reads the current glyph and draws it over the file.")
            self.connect(compare.clicked, lambda *args: self.compare())
            self.set_actions(page, more=[compare], primary=compare)
            self.set_status("Open a glyph and choose a reference.")

        def failure(self, error: Exception) -> None:
            self.set_status(str(error))

        def compare(self) -> None:
            """Read both inputs fresh; clear any stale or partly built scene on failure."""
            self.clear_scene()
            try:
                svg = getattr(qt, "QtSvg", None)
                if svg is None or not hasattr(svg, "QGraphicsSvgItem"):
                    raise ValueError(
                        "This FontLab Qt build does not expose QGraphicsSvgItem."
                    )
                filename = reference_file(
                    str(value(self.source_entry, "text"))
                )
                label, path = capture_outline()
                flipped = gui.QTransform(1.0, 0.0, 0.0, -1.0, 0.0, 0.0).map(path)
                reference = svg.QGraphicsSvgItem(str(filename))
                # Enroll before validation so every failure clears the item and renderer.
                self.canvas.addItem(reference)
                renderer = reference.renderer()
                if not renderer.isValid():
                    raise ValueError("Qt cannot render this SVG file.")
                if renderer.animated():
                    raise ValueError(
                        "Use a static SVG reference; animated SVG is refused."
                    )
                source = reference.boundingRect()
                target = flipped.boundingRect()

                def box(rectangle: Any) -> tuple[float, ...]:
                    return tuple(
                        float(value(rectangle, name))
                        for name in ("x", "y", "width", "height")
                    )

                renderer.setAspectRatioMode(core.Qt.IgnoreAspectRatio)
                self.reference_boxes = (
                    box(source),
                    box(value(renderer, "viewBoxF")),
                    box(target),
                )
                self.reference_item = reference
                self.view_caption = label
                self.change_opacity()
                if not self.reposition_reference():
                    return
                reference.setZValue(0.0)
                pen = gui.QPen(gui.QColor("#246fb5"))
                pen.setCosmetic(True)
                glyph_item = self.canvas.addPath(
                    flipped, pen, gui.QBrush(core.Qt.NoBrush)
                )
                glyph_item.setZValue(1.0)
                self.reposition_reference()
            except (ValueError, RuntimeError, TimeoutError) as error:
                self.clear_scene()
                self.failure(error)

        def clear_scene(self) -> None:
            """Drop item wrappers before scene.clear deletes native objects."""
            self.reference_item = None
            self.reference_boxes = None
            self.canvas.clear()

        def change_opacity(self) -> None:
            """Update only the loaded item; never reread the file or current glyph."""
            try:
                if self.reference_item is not None:
                    self.reference_item.setOpacity(
                        float(value(self.opacity_control, "value"))
                    )
            except (ValueError, RuntimeError, TimeoutError) as error:
                self.failure(error)

        def reposition_reference(self) -> bool:
            """Switch placement using cached numeric boxes, without another capture."""
            try:
                if self.reference_item is None or self.reference_boxes is None:
                    return False
                font_units = (
                    int(value(self.mode_choice, "currentIndex")) == 1
                )
                matrix = reference_matrix(*self.reference_boxes, font_units)
                self.reference_item.setTransform(gui.QTransform(*matrix))
                bounds = self.canvas.itemsBoundingRect()
                self.canvas.setSceneRect(bounds)
                self.viewer.fitInView(bounds, core.Qt.KeepAspectRatio)
                mode = (
                    "Font units: SVG user unit = font unit"
                    if font_units
                    else "Fit silhouette: normalized display scale"
                )
                self.set_status(
                    f"{self.view_caption} — snapshot. {mode}; source file unchanged."
                )
                return True
            except (ValueError, RuntimeError, TimeoutError) as error:
                self.clear_scene()
                self.failure(error)
                return False

    return Panel

def show(window: Any) -> Any:
    """Float the window and keep it until Close."""
    from fontlab_python_lessons.script_window import show_window

    show_window(window, KEY)
    return window


def main() -> Any:
    """Open via the host registry; never construct another application."""
    from fly import fl, qt

    try:
        return show(panel_type(qt)())
    except (ValueError, RuntimeError, TimeoutError) as error:
        import fly.ap.qt.dialogs as qt_dialogs  # noqa: PLR0402 - Fly module import

        qt_dialogs.run_standard_message_box(
            qt, fl.MainWindow(), TITLE, str(error), "Warning", qt.QtGui.QMessageBox.Ok
        )
        return None


if __name__ == "__main__":
    main()
