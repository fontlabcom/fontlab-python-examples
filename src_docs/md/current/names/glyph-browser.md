---
this_file: src_docs/md/current/names/glyph-browser.md
tags: ["Names"]
categories: ["Names"]
---

# Glyph Browser

Glyph Browser: Inspect character information, search glyph names, browse the metadata tree and use glyph-name completion. These tabs help locate existing glyphs and inspect their stored metadata. A match does not rename or encode a glyph. Keep the glyph preview and its layer context in view when comparing results.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28.

Tabs: Character Info; Glyph Finder; Glyph Metadata Tree; Glyph Name Completion.

How to use: Open the font and choose this tool from Names. Choose the
named tab for the task, enter its inputs and inspect its result before using
an action. Refresh reads the tool's source context. Preview Changes prepares
the selected task for review; Apply Changes is available for supported edits.
Read-only tasks keep their inspection, copy or export actions separate from
font changes. A refusal explains which input or context must be corrected.

The window groups the original task controls with a shared preview and resizeable
layout. Switching fonts elsewhere is not a request to transfer an existing
plan to that font. Recheck the selected glyphs, source, target and layer before
applying work, and refresh when the source changes. Close ends the tool session;
it does not save the borrowed font. Source credits and help appear in About.

Run **Names > Glyph Browser** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `cb5a1389ed2e839cc7ac3ebb872aaf468f6a96e6ac9c7a7eed93608a0c05d745`

[Python source at `72fdfd90d90a`](https://github.com/fontlabcom/fontlab-python-examples/blob/72fdfd90d90a130b71eaf1176ee3ffc90ecf1a8b/Scripts/Names/Glyph%20Browser.py)
