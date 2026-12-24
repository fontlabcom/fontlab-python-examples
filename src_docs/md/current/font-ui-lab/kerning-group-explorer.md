---
this_file: src_docs/md/current/font-ui-lab/kerning-group-explorer.md
tags: ["Font UI Lab"]
categories: ["Font UI Lab"]
---

# Kerning Group Explorer

Explore groups and kerning with two linked previews in one retained window.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28 with Fontport (fontlab-fontport).

Use: Select a group, then Use selected group as left or right to stage that key.
The opposite key and typed value stay unchanged. Group actions edit membership;
accepted edits revalidate the pair. Rename/delete does not rewrite kerning keys.
The group preview shows the selected member; the pair proof uses each group's
first member with its actual effective kerning, which may differ from the group
row value; it does not show every combination. Apply/Delete write explicit kerning.

Safety: Use an owned test font. Both editors capture one font at launch; changing
active fonts does not retarget them. Native edits follow its current master and
may refuse unsupported history data. Closing does not save or close the borrowed
font. Native Undo/Redo, painting and saved-font acceptance remain separate.

Run **Font UI Lab > Kerning Group Explorer** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `f88bd90ea18b0e10b8dad8d4b7d3c52307512f6a9f00d9e9332754dc726ce1b7`

[Python source at `28d5b9f8f772`](https://github.com/fontlabcom/fontlab-python-examples/blob/28d5b9f8f77214ffbba59922d33c591d4583822d/Scripts/Font%20UI%20Lab/Kerning%20Group%20Explorer.py)
