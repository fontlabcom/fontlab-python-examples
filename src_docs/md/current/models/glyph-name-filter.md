---
this_file: src_docs/md/current/models/glyph-name-filter.md
tags: ["Models"]
categories: ["Models"]
---

# Glyph Name Filter

Filter real glyph names with a Qt list model, then select chosen results.

Open a font and run this script from Models in FontLab's Scripts menu. Enter a
prefix and click Apply Prefix. Choose rows, then click Select Chosen Rows to
change Font window selection. Refresh reads a new font/master/name snapshot.
The panel refuses stale results. It never changes glyph data or preferences.

Install fontlab-python-lessons, fontlab-fly and fontlab-fontlabapp in FontLab's
Python3.11 environment. The package uses fly.ap for shared native access and
owned signal/window cleanup. This keeps the lesson focused on list models.

Run **Models > Glyph Name Filter** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `252a50d7f6727e36c998849406d1d8a5c030d1fbd1a6b7ecab53f1213a1454e7`

[Python source at `001add22caf8`](https://github.com/fontlabcom/fontlab-python-examples/blob/001add22caf8157391226189a85e8c7645e2aecb/Scripts/Models/Glyph%20Name%20Filter.py)
