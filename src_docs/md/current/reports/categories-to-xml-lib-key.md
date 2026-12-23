---
this_file: src_docs/md/current/reports/categories-to-xml-lib-key.md
tags: ["Reports"]
categories: ["Reports"]
---

# Categories to XML Lib Key

Export a complete ordered public.openTypeCategories UFO lib fragment.

Setup: FontLab 9, Python 3.11, Fly, App>=1.2.28, fontlab-glyport and glyphsLib.

Open a font and run this command. The read-only modeless panel includes every
native glyph in font order. Select the XML for manual insertion into a UFO's
lib dictionary. Mark becomes mark; every other category becomes base, including
ligatures and unknown glyphs, exactly as in Simon Cozens' MIT source. Glyph names
are XML-escaped. Empty fonts produce an empty dictionary. No file is written.

Glyport's GSGlyph.category policy supplies categories from maintained glyphsLib
GlyphData: names first, Unicode fallback for unknown names. Explicit GDEF class
is not a substitute.
Refresh rebuilds the full snapshot; a changing source or missing dependency
clears the report and shows the failure. Close releases the owned callbacks.
No clipboard, preferences, Output, selection, history or font writers are used.
Native getter preservation and actual panel behavior await native acceptance.
Adapted from Simon Cozens' Categories to XML lib key.py; see NOTICE.

Run **Reports > Categories to XML Lib Key** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `2c4559d841a573306e7b9bec791664c31aa6ed4c8cf2a3797f8264460a8d9bdb`

[Python source at `382ce0046e4c`](https://github.com/fontlabcom/fontlab-python-examples/blob/382ce0046e4cf9dc843bbb77947bb07235ac60aa/Scripts/Reports/Categories%20to%20XML%20Lib%20Key.py)
