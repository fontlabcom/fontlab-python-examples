---
this_file: src_docs/md/current/font-ui-lab/node-counts-across-masters.md
tags: ["Font UI Lab"]
categories: ["Font UI Lab"]
---

# Node Counts Across Masters

Compare glyph point counts across the captured font masters.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28 with Fontport (fontlab-fontport).

What: Choose a reference master and select a glyph in the browser to compare its point counts. Differences describe stored contour points; they do not change outlines or repair compatibility. Missing master layers remain explicit rather than appearing as empty outlines.

Use: Open a FontLab font, then run this menu command. The window borrows the
captured document handles and owns only its controls, preview and callbacks.
Changing the active document does not retarget a captured font silently. Close
this window when finished; reopening it captures the available documents again.

Safety: These are read-only reports of stored font data, not unfinished edits
held in a different scripting wrapper. No font is created, saved, edited or
closed, and no master or document selection is changed by the report. A missing
or closed font is reported by the shared window. Native rendering, window
lifetime and complete font/history preservation require separate host checks.

Run **Font UI Lab > Node Counts Across Masters** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `5a738ff20b472cd4c072c0d0ab4f85863502afc2b65328222b6330ec499152f9`

[Python source at `72fdfd90d90a`](https://github.com/fontlabcom/fontlab-python-examples/blob/72fdfd90d90a130b71eaf1176ee3ffc90ecf1a8b/Scripts/Font%20UI%20Lab/Node%20Counts%20Across%20Masters.py)
