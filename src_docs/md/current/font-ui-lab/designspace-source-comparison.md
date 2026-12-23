---
this_file: src_docs/md/current/font-ui-lab/designspace-source-comparison.md
tags: ["Font UI Lab"]
categories: ["Font UI Lab"]
---

# Designspace Source Comparison

Compare two stored source layers of the current font.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28 with Fontport (fontlab-fontport).

Choose reference/comparison layers and a glyph to inspect advance widths and
structural compatibility. Refresh repeats the read of the captured font, without
switching masters. Missing glyphs and closed fonts are shown as errors.

When supplied by the installed App, Open designspace reads an external
.designspace and its UFO sources read-only. It compares source metrics, widths,
glyph sets and structural compatibility; it does not interpolate outlines.
Cancel, read failure or window closure preserves the prior report. Cancellation
checks are cooperative and cannot interrupt blocking file reads. Owned UFO
handles are released; the borrowed FontLab font is never edited, saved or closed.

The table uses detached backend reads, so unfinished edits held in another
scripting wrapper are excluded. A missing glyph is reported as missing rather
than assigned a zero advance. Zero and fractional widths remain meaningful.
Compatibility checks ordered contour/node types and anchor/component name sets;
it does not compare coordinates, component transforms, hints or interpolation
results. Matching reports therefore do not certify variable-font export.

The window keeps the font captured when the script starts. Changing the host's
current font does not retarget it. Closing the window disconnects its owned
callbacks and releases its widgets without closing the borrowed document.
Native painting, lifecycle and whole-font preservation remain unqualified.

Run **Font UI Lab > Designspace Source Comparison** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `9eb824a9dc1e97480e479caf180dbbad7b084c0014b0c8ff04c93ec2cc2f4c65`

[Python source at `72fdfd90d90a`](https://github.com/fontlabcom/fontlab-python-examples/blob/72fdfd90d90a130b71eaf1176ee3ffc90ecf1a8b/Scripts/Font%20UI%20Lab/Designspace%20Source%20Comparison.py)
