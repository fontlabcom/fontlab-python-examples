---
this_file: src_docs/md/current/utilities/text-holder.md
tags: ["Utilities"]
categories: ["Utilities"]
---

# Text Holder

Keep proof text in an editable, persistent floating scratchpad.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28.

What it does:
    Find highlights the first literal match. Find & Replace changes matches in the
    selection or the whole text. Save stays open; Save & Close and Ignore & Close
    retain their distinct actions. Saved UTF8 text recovers on the next launch.

    Independently implemented from Reza Bohloul, Window/Text holder.py.
    No original body is copied or executed; original licence is undeclared.
    See NOTICE.

How it works:
    Open the shared App text-holder editor through Fly. Use its persistent
    text store, literal Find and selection-aware replacement without accessing
    glyph geometry.

Why this design:
    A persistent scratchpad keeps proof text between launches without putting
    temporary material into a glyph note or font metadata.

How to use:
    Run Utilities > Text Holder. Enter text, use Find or Find & Replace and
    choose Save, Save & Close or Ignore & Close according to the required
    persistence action.

Benefit:
    Keep reusable proof text available beside FontLab without changing the
    font.

Run **Utilities > Text Holder** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `450d3a10e58571b8c1f289dcad666cce9e02e10056cb76ab9f7bc4ebd4c5c906`

[Python source at `72fdfd90d90a`](https://github.com/fontlabcom/fontlab-python-examples/blob/72fdfd90d90a130b71eaf1176ee3ffc90ecf1a8b/Scripts/Utilities/Text%20Holder.py)
