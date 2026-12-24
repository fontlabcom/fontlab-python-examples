---
this_file: src_docs/md/current/font-ui-lab/detached-transform-preview.md
tags: ["Font UI Lab"]
categories: ["Font UI Lab"]
---

# Detached Transform Preview

Preview one explicitly chosen layer/glyph without writing the captured font.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28 with Fontport (fontlab-fontport).

What: Compare a detached affine result with its immutable before snapshot.
Use: Choose a layer and glyph, Capture, then edit the existing transform fields.
Refresh reads the same captured font. Save settings creates a chosen new JSON;
Show script displays text without execution. Closing never closes the source.
Snapshot: Capture reads backend-stored outlines, not unfinished changes held in
borrowed scripting wrappers. Only the selected glyph, its reachable component
bases and required image bytes enter the private models. Missing bases, cycles
or unavailable resources refuse the snapshot. Changing the layer or glyph clears
the prior proof; choose the new target explicitly before Capture. Switching the
host's current font never retargets an already opened window. After closing the
source, the detached copy can still be inspected, but Refresh cannot read it.
Safety: Use an owned test font. No font Apply/save/export is provided. Native
metadata/resource completeness and FontLab lifetime/rendering remain unqualified.

Run **Font UI Lab > Detached Transform Preview** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `b6a452758c7f385a3d1a265b881eba5475c5fdad2fed13a5f0f58b7fd393cd03`

[Python source at `28d5b9f8f772`](https://github.com/fontlabcom/fontlab-python-examples/blob/28d5b9f8f77214ffbba59922d33c591d4583822d/Scripts/Font%20UI%20Lab/Detached%20Transform%20Preview.py)
