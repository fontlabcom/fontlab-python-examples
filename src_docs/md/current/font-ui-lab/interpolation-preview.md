---
this_file: src_docs/md/current/font-ui-lab/interpolation-preview.md
tags: ["Font UI Lab"]
categories: ["Font UI Lab"]
---

# Interpolation Preview

Inspect a read-only interpolation preview at a designspace location.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28 with Fontport (fontlab-fontport).

What: Designspace location controls drive the existing two-master linear outline
preview. Choose a glyph and location to inspect the result; unsupported source
configurations and incompatible outlines are reported instead of being changed.

Use: Open a FontLab font and run this tool. The shared show(font, parent=None)
entry captures that font once; switching the current document does not retarget
the window. Close the window to release its owned controls and callbacks.

Safety: This is an inspection workflow. It never applies interpolation, creates
an instance, edits or saves the font, or switches its master or selection.
The existing preview's two-master linear scope is not a general multi-axis
variation model. Native FontLab rendering and complete font/history/cache
preservation remain separate qualification checks.

Run **Font UI Lab > Interpolation Preview** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `fda02b3cecf883ab97c39fb3a2d1f44ee0e5acb8d8e4926c412e643835ff6625`

[Python source at `28d5b9f8f772`](https://github.com/fontlabcom/fontlab-python-examples/blob/28d5b9f8f77214ffbba59922d33c591d4583822d/Scripts/Font%20UI%20Lab/Interpolation%20Preview.py)
