---
this_file: src_docs/md/current/widgets/glyph-sketch-pad.md
tags: ["Widgets"]
categories: ["Widgets"]
---

# Glyph Sketch Pad

What: Sketch construction ideas over a detached current-glyph outline.
How: Capture the current glyph in the current master. Fit its complete Qt path
into an owned canvas. Use its Base and Text palette roles for painting. Store
pen strokes in font units with y increasing upward. SVG keeps a fixed stroke.
Why: A detached sketch protects the glyph while keeping meaningful coordinates.
Usage: Open a glyph, then Capture. Drag to draw. Undo Stroke removes one stroke;
Clear removes the local sketch. SVG Text produces strokes for an external vector
editor, without the reference outline. Copy SVG Text before closing to retain it.
Capture refuses to replace a nonempty sketch. Close drops scratch strokes and
always permits application quit. No font or filesystem writes occur.
Benefit: Explore construction changes beside FontLab and keep reusable SVG lines.

Setup: FontLab 9, Python 3.11, Fly and fontlabapp. Modeless panel. App owns
signals and completion.
Independent rewrite of the Qt Scribble example idea (Riverbank Computing, Nokia).
Based on the author's own FontLab sample, Apache-2.0.
Idea only; no upstream code or assets included.

Run **Widgets > Glyph Sketch Pad** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `2a9c3c8ae156b77232acd46621b9405817c86334b9075e62a52013afad322b34`

[Python source at `28d5b9f8f772`](https://github.com/fontlabcom/fontlab-python-examples/blob/28d5b9f8f77214ffbba59922d33c591d4583822d/Scripts/Widgets/Glyph%20Sketch%20Pad.py)
