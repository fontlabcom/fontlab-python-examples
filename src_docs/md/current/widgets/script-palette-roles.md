---
this_file: src_docs/md/current/widgets/script-palette-roles.md
tags: ["Widgets"]
categories: ["Widgets"]
---

# Script Palette Roles

What: Inspect the live FontLab theme palette for script-panel colours.
How: Read this panel's own palette on Refresh. List all twenty colour roles
for Active, Inactive and Disabled, plus six text/background contrast pairs.
A role missing by name is listed as unavailable; its contrast pairs are omitted.
Why: Role-based colours follow the host theme. Fixed hexadecimal themes do not.
Usage: Refresh after a theme change. Copy the report for diagnosis, or copy the
code below into a panel method. The code reads roles from that panel's palette.
Benefit: Choose readable script colours without changing FontLab preferences.
Contrast composites foreground alpha over opaque backgrounds. A translucent
background has no single ratio and is reported explicitly. Ratios describe
palette values; widget styles can render differently.

Setup: FontLab 9, Python 3.11, Fly and fontlabapp. Modeless, read-only panel.
Independent rewrite of the Qt Styles and Style Sheet example ideas
(Riverbank Computing, Nokia). Based on the author's own FontLab sample,
Apache-2.0. Idea only; no upstream code or assets included.

Run **Widgets > Script Palette Roles** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `2f4a0701c62dbcc1703e34f736a588194b9509aca347875cebead0b672695787`

[Python source at `28d5b9f8f772`](https://github.com/fontlabcom/fontlab-python-examples/blob/28d5b9f8f77214ffbba59922d33c591d4583822d/Scripts/Widgets/Script%20Palette%20Roles.py)
