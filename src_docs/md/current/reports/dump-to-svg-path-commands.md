---
this_file: src_docs/md/current/reports/dump-to-svg-path-commands.md
tags: ["Reports"]
categories: ["Reports"]
---

# Dump to Svg Path Commands

First selected layer own paths only; ordered M/L/C operands, unconditional Z and blank line after every open/closed/empty contour. Unsupported/quadratic segments refuse the whole report; not a complete SVG/component export. Own affine shape transforms are applied; projective transforms refuse the whole report.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28.

Open a font and select glyph layers before running. The owned modeless read-only
panel offers selectable text, Refresh and Close. Failures clear the entire old
report; no partial prefix is shown. No font, file, clipboard, Output, selection,
history or preference writers run. Actual native getter preservation and panel
lifetime acceptance remain pending.
Adapted from simoncozens--GlyphsScripts/Dump to SVG.py; see NOTICE.

Run **Reports > Dump to Svg Path Commands** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `6440b1038e238d1464f7a5433f8cba5a1a8a8efa3a05ff9daedd77329668c753`

[Python source at `382ce0046e4c`](https://github.com/fontlabcom/fontlab-python-examples/blob/382ce0046e4cf9dc843bbb77947bb07235ac60aa/Scripts/Reports/Dump%20to%20Svg%20Path%20Commands.py)
