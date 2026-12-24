---
this_file: src_docs/md/current/components/count-badges.md
tags: ["Components"]
categories: ["Components"]
---

# Count Badges

A painted card per selected glyph: its drawing plus component and contour counts for every master.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28.

What it does:
    Accent badges count components, muted badges count the glyph's own contours; a
    master that differs from the first one is marked with a dot, and auto layers are
    labelled. A quick way to see which glyphs are composites, outlines or a mix.
    Nothing in the font is changed.

How it works:
    Use the shared component card view for the selected glyphs. Draw each
    glyph and count its own contours and components per master, marking
    differences from the first master.

Why this design:
    Counts beside the drawing make mixed outline/component construction easier
    to spot than names alone.

How to use:
    Select glyphs and run Components > Count Badges. Inspect each master's
    badges, mismatch dots and automatic-layer labels; scroll or resize to view
    more cards.

Benefit:
    Review construction differences without decomposing components or editing
    layer geometry.

Run **Components > Count Badges** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `e7b3f9aa3f7c744f4fdd389f7fe6ccee120322b73ad17a632941358fa54f49bb`

[Python source at `28d5b9f8f772`](https://github.com/fontlabcom/fontlab-python-examples/blob/28d5b9f8f77214ffbba59922d33c591d4583822d/Scripts/Components/Count%20Badges.py)
