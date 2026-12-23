---
this_file: src_docs/md/current/font-ui-lab/font-info-and-vertical-metrics.md
tags: ["Font UI Lab"]
categories: ["Font UI Lab"]
---

# Font Info and Vertical Metrics

Stage font information beside the captured font's vertical metrics report.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28 with Fontport (fontlab-fontport).

Use: Open a font and run this tool. Edit information and explicitly Apply, or
Revert to reload it. Refresh metrics report preserves staged edits. Values are
for the captured font's current info source, not an all-master comparison.
The report lists OS/2 typo, hhea and Windows ascent/descent values, retaining
unset values separately from explicit zero. If a metric cannot be read or is
not finite, the report clears and shows the error; Refresh retries the read.
Switching the active font does not retarget this window. Open another instance
to edit another font. Closing the window disconnects its callbacks and releases
only its owned controls, leaving the borrowed document open.
The shared editor validates writes; the report never writes, saves or closes
fonts. Native history and saved/reopened behavior need separate qualification.

Run **Font UI Lab > Font Info and Vertical Metrics** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `00c9cb8418f00ce05a9e2ba2919fbb2602de14af56c66f10742ff107e30858b6`

[Python source at `382ce0046e4c`](https://github.com/fontlabcom/fontlab-python-examples/blob/382ce0046e4cf9dc843bbb77947bb07235ac60aa/Scripts/Font%20UI%20Lab/Font%20Info%20and%20Vertical%20Metrics.py)
