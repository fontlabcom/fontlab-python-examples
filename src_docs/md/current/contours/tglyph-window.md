---
this_file: src_docs/md/current/contours/tglyph-window.md
tags: ["Contours"]
categories: ["Contours"]
---

# TGlyph Window

View and edit one glyph of the current font on a layer you choose.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28 with Fontport (fontlab-fontport).

What: Opens a modeless TGlyph window on FontLab's current glyph and the
default layer. The canvas draws the filled outline, on-curve and off-curve
points with handles, the start point, components, named anchors, the
baseline, the advance box and the vertical metric lines. Choose another layer
from the layer list, type a glyph name, or step with Prev and Next. Turn on
"Follow FontLab current glyph" to switch with FontLab. Edits you make in
FontLab, and Undo or Redo, appear in the window shortly after.

Use: Open a font and run Contours > TGlyph Window. Zoom with the wheel, + and -,
or 0 to fit; pan with space-drag or a middle-button drag. Click a point to
select it, Shift-click to add or remove one, or drag a selection rectangle.
Drag selected points, nudge them with the arrow keys (Shift: 10 units) or
press Delete to remove them. Press P for the pen tool to add line points to a
new contour; click its first point to close it, press Escape to end it and V
to return to selection.

Safety: Each gesture writes once, on release or on the key, and only to the
shown layer, as one undo step; each auto-repeated nudge is a separate step. A
drag only previews until you release it, and a refused write is undone with
its reason in the status line. FontLab writes are refused for glyphs with
several, transformed or hinted shapes, or fractional anchors. The pen tool's first
click leaves a one-point contour. Components are shown but not editable. It
writes no preferences or clipboard, and prints a message to Output only when
App or Fly is missing. Round-trip with a live FontLab font is not yet verified
natively; try it on a copy first.

Source: Original workflow built on the shared App TGlyph window
(fly.ap.fontui.tglyph), Apache-2.0.

Run **Contours > TGlyph Window** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `263f8fbe24adb660d8ec91cb695de0092af38f664827fa21b3b91be299157120`

[Python source at `382ce0046e4c`](https://github.com/fontlabcom/fontlab-python-examples/blob/382ce0046e4cf9dc843bbb77947bb07235ac60aa/Scripts/Contours/TGlyph%20Window.py)
