---
this_file: src_docs/md/current/font-ui-lab/ufo-roundtrip-inspector.md
tags: ["Font UI Lab"]
categories: ["Font UI Lab"]
---

# UFO Roundtrip Inspector

Stage a borrowed font in a private temporary directory and inspect its roundtrip.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28 with Fontport (fontlab-fontport).

Use: Open a font and run this tool. Run the inspector to export and reopen an
owned staged UFO, then inspect the complete semantic comparison and diagnostics.
Safety: The source is never overwritten or closed. Temporary staging belongs
to the inspector. FontLab preservation, history and native UI lifetime still
require native qualification.

The inspection button runs an explicit snapshot/export/reopen/import comparison.
Read every difference and limitation in the report: a successful disk reopen
does not establish lossless native font conversion. The temporary result is
not an editable replacement for the source document. Run inspection again to
refresh the report after deliberate source changes. Closing the inspector
releases its callbacks and owned UI without closing the borrowed font.

Run **Font UI Lab > UFO Roundtrip Inspector** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `7d0285e78ff783892f64292e06e482f649c3848dec8448c50bf609600702e951`

[Python source at `28d5b9f8f772`](https://github.com/fontlabcom/fontlab-python-examples/blob/28d5b9f8f77214ffbba59922d33c591d4583822d/Scripts/Font%20UI%20Lab/UFO%20Roundtrip%20Inspector.py)
