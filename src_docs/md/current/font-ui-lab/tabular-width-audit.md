---
this_file: src_docs/md/current/font-ui-lab/tabular-width-audit.md
tags: ["Font UI Lab"]
categories: ["Font UI Lab"]
---

# Tabular Width Audit

Choose an open font and compare selected glyph advances without changing them.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28 with Fontport (fontlab-fontport).

Use: Choose a font in the window, filter its glyph names and select several
rows. Every selected glyph is compared with the first selected row in browser
order, regardless of the order in which you clicked the rows. The report shows
exact fractional advances, so nearby unequal widths remain visible. Blank and
component glyphs participate using their actual advances.

Refresh open fonts to discover newly opened documents and reacquire their
current data. Changing fonts clears the previous selection and report. Empty,
closed or unreadable fonts and invalid widths show a reason instead of an old
successful result. Fonts with identical labels remain separate choices.

Safety: This window borrows fonts. It does not change widths, outlines, host
selection, masters or font history, save files, or close any font. Close the
audit window when finished. The preview follows the selected row; it does not
change the glyph selected in a FontLab editing window.

Run **Font UI Lab > Tabular Width Audit** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `520032ba37694078d45c3c92d574a2c0c55472cd81ddd9a79ddee91b80ed49fd`

[Python source at `28d5b9f8f772`](https://github.com/fontlabcom/fontlab-python-examples/blob/28d5b9f8f77214ffbba59922d33c591d4583822d/Scripts/Font%20UI%20Lab/Tabular%20Width%20Audit.py)
