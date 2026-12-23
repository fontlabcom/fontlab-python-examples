---
this_file: src_docs/md/current/font-ui-lab/open-fonts-and-master-overview.md
tags: ["Font UI Lab"]
categories: ["Font UI Lab"]
---

# Open Fonts and Master Overview

Browse every currently open font and inspect its current master metrics.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28 with Fontport (fontlab-fontport).

What: Select a font in the browser to read its current master name and available vertical metrics. Refresh the browser after opening or closing documents. The overview uses the existing master inspection and metrics reports; it does not switch the font or its current master.

Use: Open a FontLab font, then run this menu command. The window borrows the
captured document handles and owns only its controls, preview and callbacks.
Changing the active document does not retarget a captured font silently. Close
this window when finished; reopening it captures the available documents again.

Safety: These are read-only reports of stored font data, not unfinished edits
held in a different scripting wrapper. No font is created, saved, edited or
closed, and no master or document selection is changed by the report. A missing
or closed font is reported by the shared window. Native rendering, window
lifetime and complete font/history preservation require separate host checks.

Run **Font UI Lab > Open Fonts and Master Overview** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `18b08860d3fb8c61ddac7a17f99eff1756040484348e16a4143361c5aad77879`

[Python source at `382ce0046e4c`](https://github.com/fontlabcom/fontlab-python-examples/blob/382ce0046e4cf9dc843bbb77947bb07235ac60aa/Scripts/Font%20UI%20Lab/Open%20Fonts%20and%20Master%20Overview.py)
