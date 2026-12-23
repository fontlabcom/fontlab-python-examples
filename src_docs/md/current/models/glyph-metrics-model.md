---
this_file: src_docs/md/current/models/glyph-metrics-model.md
tags: ["Models"]
categories: ["Models"]
---

# Glyph Metrics Model

Inspect real selected-glyph metrics with a read-only Qt table model.

Select glyphs in FontLab's Font window, then run this Models menu entry. The
table shows their current-master names, advances and outline left sidebearings
in font order. Zero remains zero; an em dash marks unavailable layer/outline
data. Refresh explicitly reads the current selection and master after edits.

No glyph fallback or edit occurs. Install fontlab-python-lessons and its fly/App
dependencies in FontLab's Python3.11 environment. Shared fly.ap lifetime helpers
keep the modeless panel owned and disconnect callbacks before destruction.

Run **Models > Glyph Metrics Model** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `8600a85513f0c6cb70d59f499936dbf5a2cc483e76fca698a4596cb4fc296b7e`

[Python source at `382ce0046e4c`](https://github.com/fontlabcom/fontlab-python-examples/blob/382ce0046e4cf9dc843bbb77947bb07235ac60aa/Scripts/Models/Glyph%20Metrics%20Model.py)
