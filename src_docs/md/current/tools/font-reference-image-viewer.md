---
this_file: src_docs/md/current/tools/font-reference-image-viewer.md
tags: ["Tools"]
categories: ["Tools"]
---

# Font Reference Image Viewer

Inspect font reference artwork with the complete original image viewer.

Purpose:
    Examine scans, lettering samples and other local reference artwork while
    designing a font. Zoom, scroll, fit and print the image without editing it.
Setup:
    FontLab9, Python3.11, Fly and App>=1.2.28. No open font is
    required. Use FontLab's existing Qt runtime; install no alternate Qt binding.
Run:
    Open chooses a readable image. Cancel keeps the current view. Invalid files
    leave its image and zoom unchanged. Use View for zoom, Normal and Fit. Print
    opens an asynchronous owned printer dialog only on your explicit action.
Result:
    Free zoom preserves the current scale when Fit is switched off. Printing draws the original image at the printer origin.
Compatibility:
    Close/Escape releases owned dialogs, painters and callbacks. Inputs and font
    data are unchanged.
    Historical source: rescued/part2/ports/widgets/pyqt-official/imageviewer-16456ba02f4b79cc.py

Run **Tools > Font Reference Image Viewer** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `27814e098e6b2b666259ba48d7670835f0c4e1a83dae347ff90a7a9b863989f5`

[Python source at `72fdfd90d90a`](https://github.com/fontlabcom/fontlab-python-examples/blob/72fdfd90d90a130b71eaf1176ee3ffc90ecf1a8b/Scripts/Tools/Font%20Reference%20Image%20Viewer.py)
