---
this_file: src_docs/md/current/font-ui-lab/kerning-proof-workbench.md
tags: ["Font UI Lab"]
categories: ["Font UI Lab"]
---

# Kerning Proof Workbench

Inspect explicit kerning and group fallback beside a linked glyph proof.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28 with Fontport (fontlab-fontport).

Use: Open a font and launch this window. Select a stored pair or type the left
and right glyph/group names. Apply writes the value; Delete removes the explicit
pair and reveals any group fallback. Zero is an explicit value. Reload rereads
the same font; the sequence also accepts independent slash-prefixed glyph names.
Group proofs use the first group member. Toggle proof kerning to compare spacing.

Safety: Apply and Delete change kerning in the font captured at launch. Switching
the active font does not retarget the window. Native edits follow the captured
font's current master and refuse unsupported fractional history. Use an owned
test font. Closing this window does not save or close the borrowed font. Missing
or stale fonts refuse editing; native Undo/Redo and saved-font qualification
remain separate from ordinary source tests.

Run **Font UI Lab > Kerning Proof Workbench** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `a25a27a76d912a59f510777290bf536386ec894544bb2cc695fcf08069514937`

[Python source at `382ce0046e4c`](https://github.com/fontlabcom/fontlab-python-examples/blob/382ce0046e4cf9dc843bbb77947bb07235ac60aa/Scripts/Font%20UI%20Lab/Kerning%20Proof%20Workbench.py)
