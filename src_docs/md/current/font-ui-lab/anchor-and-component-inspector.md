---
this_file: src_docs/md/current/font-ui-lab/anchor-and-component-inspector.md
tags: ["Font UI Lab"]
categories: ["Font UI Lab"]
---

# Anchor and Component Inspector

Browse anchors and component references with a linked glyph preview.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28 with Fontport (fontlab-fontport).

Use: Open this window with a font available, filter the glyph names and select a
glyph. The anchor table lists each anchor's name and coordinates in the order
provided by that glyph. Repeated names and unnamed anchors remain separate rows;
the inspection does not merge them or decide which should be kept. The preview
displays anchors and outline points alongside the selected glyph.

The component table lists direct component references and their complete six-value
affine transformations. It shows the source records, so nested components are not
flattened into extra table rows. The linked outline can resolve component geometry
for display. A missing component, cyclic reference or invalid transformation can
produce a diagnostic while useful direct anchor and component records remain
visible. This helps distinguish the stored references from their drawable result.

Safety: This is a read-only inspection of the current borrowed font. It does not
rename anchors, replace components, transform outlines, save a file, or close the
font. With no font, no selection or unreadable glyph data, the relevant tables and
preview clear. Close the inspection window when finished.

Run **Font UI Lab > Anchor and Component Inspector** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `1eaf5be07b38b4132f887796e97bb7ba52ba5734fee1f80a80f5db793051df14`

[Python source at `28d5b9f8f772`](https://github.com/fontlabcom/fontlab-python-examples/blob/28d5b9f8f77214ffbba59922d33c591d4583822d/Scripts/Font%20UI%20Lab/Anchor%20and%20Component%20Inspector.py)
