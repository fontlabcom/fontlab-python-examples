---
this_file: src_docs/md/current/font-ui-lab/feature-source-and-proof.md
tags: ["Font UI Lab"]
categories: ["Font UI Lab"]
---

# Feature Source and Proof

Edit stored feature source and refresh an independent glyph proof.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28 with Fontport (fontlab-fontport).

What: Link feature source and the existing glyph sequence for one captured font.
Use: Edit a block, choose explicit proof text or /glyph names, then Apply source.
Accepted Apply refreshes the proof once. Refresh proof retries only the view.
Feature source is stored, not compiled. Unicode and kerning placement does not
apply OpenType substitutions or positioning; unchanged positions are expected.

Safety: Use an owned test font. Active-font changes do not retarget this window.
External changes retain dirty drafts with a warning; explicit Apply can overwrite
newer source. Revert reloads stored source. Original paragraph separators remain
inspect-only; unsupported input is refused. Closing never saves or closes the
borrowed font. Native history, painting and saved-font acceptance remain separate.

Run **Font UI Lab > Feature Source and Proof** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `6cc9aa7b8189b4cc0c6f21471b6c3a1e1b8525e5bbdfc9571976613aed7f5393`

[Python source at `72fdfd90d90a`](https://github.com/fontlabcom/fontlab-python-examples/blob/72fdfd90d90a130b71eaf1176ee3ffc90ecf1a8b/Scripts/Font%20UI%20Lab/Feature%20Source%20and%20Proof.py)
