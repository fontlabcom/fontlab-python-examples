---
this_file: src_docs/md/current/font-ui-lab/representation-and-notification-explorer.md
tags: ["Font UI Lab"]
categories: ["Font UI Lab"]
---

# Representation and Notification Explorer

Inspect selected glyph representations and observed cache refresh notifications.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28 with Fontport (fontlab-fontport).

Use: Open a font, run this tool and select glyphs in its browser. Inspect the
representation results and notification/cache status; unsupported capabilities
remain explicit. The window keeps the font captured when it opened.
Safety: This explorer does not edit glyph geometry or save the source. Native
FontLab notification delivery, cache preservation and UI lifetime still require
qualification.

Select a glyph in the inspector browser to attach its supported change observer
and read the representation values and cache-presence observations. Refresh
reads that same selected glyph again. A notification refresh is reported only
when the observer callback actually arrives; an unsupported notification or
cache API is shown as unavailable. No global font update queue is cleared.
Close the window to detach its observer and release the preview callbacks.
Selecting a different glyph changes only the inspector target.

Run **Font UI Lab > Representation and Notification Explorer** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `c7e5a00598fec8ce71858775f43edf08cc037129b6bf494ac74f8689014bb274`

[Python source at `28d5b9f8f772`](https://github.com/fontlabcom/fontlab-python-examples/blob/28d5b9f8f77214ffbba59922d33c591d4583822d/Scripts/Font%20UI%20Lab/Representation%20and%20Notification%20Explorer.py)
