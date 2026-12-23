---
this_file: src_docs/md/current/font-ui-lab/unicode-and-glyph-order-explorer.md
tags: ["Font UI Lab"]
categories: ["Font UI Lab"]
---

# Unicode and Glyph Order Explorer

Explore Unicode assignments and glyph order with a linked name sequence.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28 with Fontport (fontlab-fontport).

Use: Open this window with a font available and browse or filter its glyph names.
The initial sequence follows the font's catalogue order. Selecting glyphs in the
browser builds a sequence of those names; the sequence field also accepts repeated
slash-prefixed names such as /A /A /V. Click a sequence occurrence or use its
navigation keys to inspect that occurrence without renaming or reordering glyphs.

The detail table shows the glyph name, its sequence occurrence index, its positions
in the catalogue and all Unicode values assigned to the glyph. Code points are
shown together with their characters, including characters outside the Basic
Multilingual Plane. Unencoded glyphs are labelled explicitly. Selecting a repeated
name reports the selected occurrence, rather than collapsing all matching names
into one sequence position. The linked preview follows that occurrence.

Safety: This is a read-only inspection of the current borrowed font. It does not
write Unicode assignments, glyph order or sequence text back into the font, save a
file, or close the font. Missing fonts, unreadable sequence data and failed refreshes
clear occurrence details and the linked preview. Close the window when finished.

Run **Font UI Lab > Unicode and Glyph Order Explorer** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `9c424a8ff85aaf34e994e0b62f408d3c0d02a76645942065ffaa58814d2827d0`

[Python source at `382ce0046e4c`](https://github.com/fontlabcom/fontlab-python-examples/blob/382ce0046e4cf9dc843bbb77947bb07235ac60aa/Scripts/Font%20UI%20Lab/Unicode%20and%20Glyph%20Order%20Explorer.py)
