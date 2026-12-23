# this_file: Scripts/Designer/Em Star Polygon.py
# SPDX-License-Identifier: Apache-2.0
# historical source: rescued/part2/ports/designer/pyqt-official/polygonwidget-773db5c24ae98ffb.py
# historical source sha256: c96726078578bad1e6651507493d0a0914a98d35b54ed0553f215c01bdcd3b57
# historical source: rescued/part3/pyqt-official-ports/ports/designer/pyqt-official/polygonwidget-773db5c24ae98ffb.py
# historical source sha256: 4d3016d00e140cfa1985aface43fd8f792dd4fff4b1cb015f9980ea56e0a3481
"""What: Draw a star polygon in the current FontLab layer as one Undo step.
How: Alternate radii in font units, with Y up. Centre the contour on half the
active layer advance and half its associated master's FontMetrics cap height.
Why: Start ornamental glyphs from repeatable, font-sized construction.
Usage: Open a glyph. Set tips, radii in ems and rotation. Generate Preview,
then Draw in Current Layer. Each Draw adds one closed contour in a new shape.
Auto layers and bases of auto composites are refused. Read-back checks the
new contour and verifies every pre-existing shape's geometry. Layers without an
associated master are refused. Draw coordinates use whole-unit half-up rounding
(ties away from zero); read-back allows 0.5 units on each new-node coordinate.
A partial-write error directs you to Edit > Undo.
Benefit: Create geometric artwork directly in the active glyph layer.

The read-only shape preview is centred at the origin; drawing placement uses
the current advance and cap height. Equal radii produce a regular polygon with
twice the tip count. Positive rotation turns counterclockwise.
SVG is secondary output for an external vector editor. Generate Preview, then
copy the SVG text or Save New SVG to a new absolute .svg path. SVG uses a
Y-down em square and contains no font metrics, anchors or hints.
Setup: FontLab 9, Python 3.11, Fly and fontlabapp. Modeless panel.
The App panel owns signals and completion. No painter or plugin is needed.

Independent rewrite of the Qt polygonwidget example idea, David Boddie and
Trolltech ASA. Based on the author's own FontLab sample, Apache-2.0.
No upstream code or assets copied.
"""

import math
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from typing import Any


TITLE = "Em Star Polygon"


def polygon_points(
    upm: float, tips: int, outer: float, inner: float, rotation: float
) -> list[tuple[float, float]]:
    """Return Y-up points centred at the origin. Radii are em fractions.

    Reject invalid values before computing floating-point coordinates.
    Preview uses these points. SVG formats six decimals; Draw rounds the
    translated points to whole units. Keep both radii inside the em square.
    """
    numbers = (upm, outer, inner, rotation)
    if any(
        isinstance(n, bool)
        or not isinstance(n, (int, float))
        or (isinstance(n, float) and not math.isfinite(n))
        for n in numbers
    ):
        raise ValueError("Use finite numeric UPM, radii and rotation values.")
    if not 16 <= upm <= 16384:
        raise ValueError("Use a font UPM between 16 and 16384.")
    if type(tips) is not int or not 3 <= tips <= 128:
        raise ValueError("Use an integer tip count between 3 and 128.")
    if not 0.001 <= inner <= outer <= 0.5 or not 0 <= rotation <= 360:
        raise ValueError("Use 0.001 <= inner <= outer <= 0.5 em and 0..360 degrees.")
    points: list[tuple[float, float]] = []
    for index in range(tips * 2):
        angle = math.radians(rotation % 360) + index * math.pi / tips
        radius = upm * (outer if index % 2 == 0 else inner)
        points.append((radius * math.cos(angle), radius * math.sin(angle)))
    return points


def polygon_svg(
    upm: float, tips: int, outer: float, inner: float, rotation: float
) -> str:
    """Return Y-down SVG in an em square for an external vector editor."""
    points: list[str] = [
        f"{upm / 2 + x:.6f},{upm / 2 - y:.6f}"
        for x, y in polygon_points(upm, tips, outer, inner, rotation)
    ]
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {upm:g} {upm:g}" '
        f'width="{upm:g}" height="{upm:g}">\n'
        f'  <polygon fill="black" points="{" ".join(points)}"/>\n</svg>\n'
    )


def current_svg(tips: int, outer: float, inner: float, rotation: float) -> str:
    """Read and fence the current font UPM. Refuse a missing or changed font."""
    import fly.ap.core.scripting as scripting  # noqa: PLR0402 - Fly module import

    package = scripting.current_package()
    if package is None:
        raise ValueError("Open a font before generating artwork.")
    identity, upm = package.id, float(package.upm)
    result = polygon_svg(upm, tips, outer, inner, rotation)
    current = scripting.current_package(identity)
    if current is None or float(current.upm) != upm:
        raise ValueError("Font or UPM changed; generate again.")
    return result


def save_svg(filename: str, text: str) -> None:
    """Save generated SVG to a new absolute path; never replace a file or link."""
    path = Path(filename).expanduser()
    if not path.is_absolute() or path.suffix.lower() != ".svg":
        raise ValueError("Enter an absolute destination path ending in .svg.")
    with path.open("x", encoding="utf-8", newline="") as stream:
        stream.write(text)


def round_unit(value: float) -> float:
    """Round a finite coordinate half-up to whole units; ties go away from zero."""
    return float(Decimal(str(value)).to_integral_value(rounding=ROUND_HALF_UP))


def layer_geometry(layer: Any, qt: Any) -> tuple:
    """Snapshot each shape's transform basis, closure and raw/transformed nodes.

    Plain values preserve shape boundaries and order without comparing wrappers
    or shape ids. Both raw and placed points catch compensating transform edits.
    """
    shapes: list[tuple] = []
    for shape in layer.shapes:
        transform = shape.transform
        basis = tuple(
            (float(p.x()), float(p.y()))
            for x, y in ((0, 0), (1, 0), (0, 1))
            for p in [transform.map(qt.QtCore.QPointF(x, y))]
        )
        contours = tuple(
            (
                bool(c.closed),
                tuple(
                    (float(n.x), float(n.y), bool(n.isOn()), float(p.x()), float(p.y()))
                    for n in c.nodes()
                    for p in [transform.map(qt.QtCore.QPointF(n.x, n.y))]
                ),
            )
            for c in shape.contours
        )
        shapes.append((basis, contours))
    return tuple(shapes)


def draw_current(
    tips: int,
    outer: float,
    inner: float,
    rotation: float,
    *,
    disclosure: dict[str, Any] | None = None,
) -> None:
    """Append one closed contour, fence context and check attached node geometry."""
    import fly.ap.core.history.glyphs as history  # noqa: PLR0402 - Fly module import
    import fly.ap.masters.inspect.model as masters  # noqa: PLR0402 - Fly module import
    import fly.ap.core.scripting as scripting  # noqa: PLR0402 - Fly module import
    from fly import fl, qt

    def context() -> tuple[Any, Any, Any, tuple]:
        """Read current ownership, active layer and its actual FontMetrics."""
        package = scripting.current_package()
        if package is None:
            raise ValueError("Open a font before drawing.")
        source = fl.CurrentGlyph()  # a FontGate glyph: find its live flGlyph
        glyph = None if source is None else package.findFgId(int(source.id))
        if glyph is None or glyph.isNull:
            raise ValueError("Open a glyph before drawing.")
        if glyph.package.id != package.id:
            raise ValueError("The active glyph belongs to another font.")
        layer = glyph.activeLayer
        if (
            layer is None
            or layer.isNull
            or layer.id not in {l.id for l in glyph.layers}
        ):
            raise ValueError("The glyph has no owned active layer.")
        width = float(layer.advanceWidth)
        master = masters.associated_master(str(layer.name), tuple(package.masters))
        if master is None:
            raise ValueError(
                "The active layer has no associated master; choose a master layer or its named backup."
            )
        cap = float(fl.FontMetrics(package, master).capsHeight)
        if not math.isfinite(width):
            raise ValueError("The current layer advance must be finite.")
        if not math.isfinite(cap) or cap <= 0:
            raise ValueError(
                "The current layer cap height must be finite and positive."
            )
        return (
            package,
            glyph,
            layer,
            (
                package.id,
                glyph.id,
                layer.id,
                str(layer.name),
                width,
                cap,
                float(package.upm),
                str(package.master),
                master,
            ),
        )

    package, glyph, layer, before = context()
    points = [
        (round_unit(x + before[4] / 2), round_unit(y + before[5] / 2))
        for x, y in polygon_points(before[6], tips, outer, inner, rotation)
    ]
    facts = history.scan_auto_facts(package)
    if context()[3] != before:
        raise ValueError("Font, glyph, layer or metrics changed; draw again.")
    original = layer_geometry(layer, qt)
    original_count = len(original)
    nodes = [fl.flNode(qt.QtCore.QPointF(x, y), nodeType="on") for x, y in points]
    contour = fl.flContour(nodes, closed=True)
    shape = fl.flShape()
    shape.addContour(contour)

    def mutate() -> None:
        """Recheck the bound inputs immediately before attaching the new shape."""
        if context()[3] != before or layer_geometry(layer, qt) != original:
            raise ValueError("Font, glyph, layer or geometry changed; draw again.")
        layer.addShape(shape)

    def read_back() -> list[str]:
        """Read the attached copy, including closure, node types and coordinates."""
        actual_shapes = layer_geometry(layer, qt)
        if context()[3] != before or len(actual_shapes) != original_count + 1:
            return ["Current context or shape count differs from the plan."]
        if actual_shapes[:-1] != original:
            return ["Pre-existing shape geometry changed."]
        contours = actual_shapes[-1][1]
        if len(contours) != 1 or not contours[0][0]:
            return ["The attached shape must hold one closed contour."]
        actual = contours[0][1]
        if len(actual) != len(points) or any(
            not n[2]
            or not math.isclose(n[3], x, abs_tol=0.5, rel_tol=0)
            or not math.isclose(n[4], y, abs_tol=0.5, rel_tol=0)
            for n, (x, y) in zip(actual, points, strict=False)
        ):
            return ["Attached polygon node coordinates or types differ from the plan."]
        return []

    result = history.commit(
        "Draw Em Star Polygon",
        [layer],
        [glyph],
        mutate,
        operation="geometry",
        facts=facts,
        read_back=read_back,
    )
    import fly.ap.core.edit_guards as _guards

    _guards.disclose(result, disclosure)
    if result.mismatches:
        raise RuntimeError(" ".join(result.mismatches) + " " + history.UNDO_HINT)


def main() -> Any:
    """Open the star window: preview, then draw in the current layer or save SVG."""
    from fontlab_python_lessons.script_window import show_window
    from fly import qt
    from fly.ap.qt.properties import value
    from fly.ap.ui import FlyWidget, set_help

    gui, core = qt.QtGui, qt.QtCore

    class Window(FlyWidget):
        """Star parameters, the drawing and the SVG; only Draw changes the font."""

        big = True

        def build(self) -> None:
            page = self.add_page("Star")
            self.tips = gui.QSpinBox(page.widget)
            self.tips.setRange(3, 128)
            self.tips.setValue(5)
            page.process_row("Outer tips", self.tips, "How many points the star has, 3 to 128.")
            controls = []
            for label, low, high, start, text in (
                ("Outer radius (em)", 0.001, 0.5, 0.45, "Centre to tip, as part of the em."),
                ("Inner radius (em)", 0.001, 0.5, 0.2, "Centre to the inner corner."),
                ("Rotation (degrees)", 0, 360, 90, "Counterclockwise; 90 puts a tip on top."),
            ):
                control = gui.QDoubleSpinBox(page.widget)
                control.setRange(low, high)
                control.setDecimals(3)
                control.setValue(start)
                controls.append(page.process_row(label, control, text))
            self.outer, self.inner, self.rotation = controls
            self.preview_scene = gui.QGraphicsScene(page.widget)
            self.preview_view = gui.QGraphicsView(self.preview_scene, page.widget)
            self.preview_view.setInteractive(False)
            self.preview_view.setBackgroundBrush(gui.QBrush(gui.QColor("#ffffff")))
            set_help(self.preview_view, "Star", "The shape in one em square.")
            self.preview_height = 320
            self.set_preview(self.preview_view)  # the drawing takes the preview place
            self.preview_box.show()
            self.output = gui.QPlainTextEdit(page.widget)
            self.output.setReadOnly(True)
            set_help(self.output, "SVG", "The star as SVG at the current font's UPM.")
            page.process.addWidget(self.output, 1)
            self.destination = page.add_row(
                page.process,
                "New SVG file",
                gui.QLineEdit(page.widget),
                "An absolute path to a file that does not exist yet.",
                stretch=True,
            )
            buttons = []
            for label, action, text in (
                ("Save New SVG", lambda: self.publish(True), "Writes the SVG to the new file."),
                ("Generate Preview", lambda: self.publish(False), "Draws the star and its SVG."),
                ("Draw in Current Layer", self.draw_polygon, "Adds one contour as one Undo step."),
            ):
                button = gui.QPushButton(label, self.widget)
                set_help(button, label, text)
                self.connect(button.clicked, lambda *args, run=action: run())
                buttons.append(button)
            self.set_actions(page, more=buttons, primary=buttons[-1])

        def parameters(self) -> tuple[int, float, float, float]:
            return (
                int(value(self.tips, "value")),
                float(value(self.outer, "value")),
                float(value(self.inner, "value")),
                float(value(self.rotation, "value")),
            )

        def draw_polygon(self) -> None:
            """Add one contour or show the shared refusal/recovery message."""
            import fly.ap.core.edit_guards as result_guards

            disclosure = {"pending_updates": (), "pending_note": ""}
            try:
                draw_current(*self.parameters(), disclosure=disclosure)
                self.set_status(
                    result_guards.append_note(
                        "Drawn one closed contour. Edit > Undo removes this action.",
                        disclosure,
                    )
                )
            except (ValueError, RuntimeError, TimeoutError) as error:
                self.set_status(result_guards.append_note(str(error), disclosure))

        def publish(self, save: bool) -> None:
            """Preview fresh artwork; retain exact output when only saving fails."""
            self.output.setPlainText("")
            self.preview_scene.clear()
            try:
                parameters = self.parameters()
                text = current_svg(*parameters)
                self.output.setPlainText(text)
                if str(self.output.toPlainText()) != text:
                    raise ValueError("Qt changed the SVG text; export refused.")
                # Unit-em preview shares the same proportions and Y-up orientation.
                points = polygon_points(1000, *parameters)
                polygon = gui.QPolygonF([core.QPointF(x, -y) for x, y in points])
                self.preview_scene.addPolygon(
                    polygon,
                    gui.QPen(core.Qt.PenStyle(core.Qt.NoPen)),
                    gui.QBrush(core.Qt.GlobalColor(core.Qt.black)),
                )
                self.preview_scene.setSceneRect(-550, -550, 1100, 1100)
                self.preview_view.fitInView(
                    -550, -550, 1100, 1100, core.Qt.KeepAspectRatio
                )
                self.set_status(
                    "Preview ready. Draw in Current Layer, or save SVG for an external vector editor."
                )
            except (ValueError, RuntimeError, TimeoutError) as error:
                self.output.setPlainText("")
                self.preview_scene.clear()
                self.set_status(str(error))
                return
            if save:
                try:
                    save_svg(str(value(self.destination, "text")), text)
                    self.set_status("Saved new SVG for an external vector editor.")
                except (ValueError, RuntimeError, OSError) as error:
                    self.set_status(str(error))

    window = Window(TITLE, package=lambda: True)  # SVG preview needs no open glyph
    show_window(window, "designer_em_star")
    window.publish(False)  # fit the drawing to the window that is now shown
    return window


if __name__ == "__main__":
    main()
