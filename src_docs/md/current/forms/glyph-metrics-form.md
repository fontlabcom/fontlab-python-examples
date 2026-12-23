---
this_file: src_docs/md/current/forms/glyph-metrics-form.md
tags: ["Forms"]
categories: ["Forms"]
---

# Glyph Metrics Form

Load a Designer form and compare a hypothetical real-glyph advance.

Open a font and run this Forms menu entry. Choose a glyph from its actual names.
Read its current-master advance and left sidebearing. Enter a hypothetical
advance and click Preview Difference. The result compares plain values only;
there is no Apply command and no font data is written. Refresh adopts current
font data. Changed fonts, masters or displayed metrics refuse stale previews.

Install fontlab-python-lessons and its fly/App dependencies in FontLab's
Python3.11 environment. The packaged .ui stays outside the Scripts menu. Its
known controls, file handles, signal callbacks and window have explicit owners.

Run **Forms > Glyph Metrics Form** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `0ea028d5c29d6084f2d53a27f925586838b094eb1a7a07cdb30913d658300480`

[Python source at `72fdfd90d90a`](https://github.com/fontlabcom/fontlab-python-examples/blob/72fdfd90d90a130b71eaf1176ee3ffc90ecf1a8b/Scripts/Forms/Glyph%20Metrics%20Form.py)
