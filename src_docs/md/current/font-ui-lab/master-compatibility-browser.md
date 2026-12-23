---
this_file: src_docs/md/current/font-ui-lab/master-compatibility-browser.md
tags: ["Font UI Lab"]
categories: ["Font UI Lab"]
---

# Master Compatibility Browser

Browse glyphs and inspect their existing master-layer compatibility report.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28 with Fontport (fontlab-fontport).

What: Select a glyph to view its preview alongside the layer compatibility findings. The report compares the registered master layers and keeps missing or unsupported data visible. Use the browser to move between glyphs without changing the document selection or current master.

Use: Open a FontLab font, then run this menu command. The window borrows the
captured document handles and owns only its controls, preview and callbacks.
Changing the active document does not retarget a captured font silently. Close
this window when finished; reopening it captures the available documents again.

Safety: These are read-only reports of stored font data, not unfinished edits
held in a different scripting wrapper. No font is created, saved, edited or
closed, and no master or document selection is changed by the report. A missing
or closed font is reported by the shared window. Native rendering, window
lifetime and complete font/history preservation require separate host checks.

Run **Font UI Lab > Master Compatibility Browser** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `5d73bece9a0ab88f1e6c983d705c348ee3ce8f9be78776d0e8148ce62be7078e`

[Python source at `72fdfd90d90a`](https://github.com/fontlabcom/fontlab-python-examples/blob/72fdfd90d90a130b71eaf1176ee3ffc90ecf1a8b/Scripts/Font%20UI%20Lab/Master%20Compatibility%20Browser.py)
