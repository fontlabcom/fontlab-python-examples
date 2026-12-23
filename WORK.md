---
this_file: WORK.md
---

## 2026-12-23 — Release 1.2.14 preparation

Updated the install and test instructions, consolidated the release notes and
reviewed the remaining acceptance checks. The branch adds 28 menu examples,
uses App's Mask mode for Copy Layers From Font, restores pinned GetGo files
and fixes Event Log startup.

Earlier records show 108 focused menu checks, ten Copy Layers and App floor
checks, and ten docs source snapshot checks passed. The earlier full
offscreen run had 565 passes and 14 GetGo failures before the pinned GetGo
files were restored. The release documentation review verified the current
26 GetGo menu hashes, 104 fixture resource hashes, 216 menu source links and
313 retained source targets directly. The docs inventory lists the correct
package versions, but its recorded lock digest differs from the current lock.

Rerun the full suites and strict docs build on the reviewed release set.
Installed and native checks, Windows, light theme, main CI, the 1.2.14 GitHub
release and the published site still need verification.

## 2026-12-23 — Issue 280 T14b

Checked all 216 menu scripts for `getMaskLayer`, `removeLayer` and
`isMaskLayer`. **Tools / Copy Layers From Font** was the only match.
It now opens App's shared teaching panel through Fly. Mask mode copies
outlines into new and existing embedded masks, keeps foreground anchors
and width, and refuses separate service masks. No other hits appeared in
`examples/` or the Lessons runtime.

Three of the six new behavior tests failed with the old script. With
App `84b21de`, all six plus four floor checks passed. The full offscreen
PySide6 6.12.1 suite went from 559 to 565 passes. The same 14 GetGo tests
failed in both runs. The menu installer requires App 1.2.44. Standalone
Lessons and the two viewer scripts retain their own lower requirements.
Ruff 0.14.10 passed on changed Python files. Native Undo, Redo and saved
fonts were not tested.

## 2026-12-23 — Issue 280 T11

The 31 Scriptmix inventory rows add 28 menus. The existing Tools finder and
free-zoom viewer already call the same Fly functions as the plain Scriptmix
menus. The second viewer wraps the same controls in an App shell. Keep the
direct example and the separate historical bounded-zoom exercise.

The requested Python 3.11 pytest command and the arm64 core variant both
stopped at collection before and after the move. The widget suite imports
PySide6. With full PySide6 offscreen and sibling App and Fly sources, 559
passed and 14 failed. All 14 GetGo failures also occurred before the move.
Changing only the launch argument quotes back to single quotes in memory
reproduced all 26 stored source and package hashes. The files and provenance
records remain unchanged. The full Scripts Ruff check reported the same
190 diagnostics before and after. Scoped lint passed.

The 108 focused menu, viewer, compilation and behaviour checks passed. All
10 Python 3.13 source snapshot checks passed before and after. No site build,
installation or native FontLab run. Refresh immutable links after commit.

### Scriptmix menu destinations

| Scriptmix path | Examples path |
| --- | --- |
| `Scripts/Components/Count Badges.py` | `Scripts/Components/Count Badges.py` |
| `Scripts/Contours/TGlyph Window.py` | `Scripts/Contours/TGlyph Window.py` |
| `Scripts/Font UI Lab/Anchor and Component Inspector.py` | `Scripts/Font UI Lab/Anchor and Component Inspector.py` |
| `Scripts/Font UI Lab/Batch UFO Recipe Workbench.py` | `Scripts/Font UI Lab/Batch UFO Recipe Workbench.py` |
| `Scripts/Font UI Lab/Designspace Source Comparison.py` | `Scripts/Font UI Lab/Designspace Source Comparison.py` |
| `Scripts/Font UI Lab/Detached Transform Preview.py` | `Scripts/Font UI Lab/Detached Transform Preview.py` |
| `Scripts/Font UI Lab/Feature Source and Proof.py` | `Scripts/Font UI Lab/Feature Source and Proof.py` |
| `Scripts/Font UI Lab/Font Info and Vertical Metrics.py` | `Scripts/Font UI Lab/Font Info and Vertical Metrics.py` |
| `Scripts/Font UI Lab/Glyph Browser and Metrics.py` | `Scripts/Font UI Lab/Glyph Browser and Metrics.py` |
| `Scripts/Font UI Lab/Interpolation Preview.py` | `Scripts/Font UI Lab/Interpolation Preview.py` |
| `Scripts/Font UI Lab/Kerning Group Explorer.py` | `Scripts/Font UI Lab/Kerning Group Explorer.py` |
| `Scripts/Font UI Lab/Kerning Proof Workbench.py` | `Scripts/Font UI Lab/Kerning Proof Workbench.py` |
| `Scripts/Font UI Lab/Master Compatibility Browser.py` | `Scripts/Font UI Lab/Master Compatibility Browser.py` |
| `Scripts/Font UI Lab/Master Width Comparison.py` | `Scripts/Font UI Lab/Master Width Comparison.py` |
| `Scripts/Font UI Lab/Node Counts Across Masters.py` | `Scripts/Font UI Lab/Node Counts Across Masters.py` |
| `Scripts/Font UI Lab/Open Fonts and Master Overview.py` | `Scripts/Font UI Lab/Open Fonts and Master Overview.py` |
| `Scripts/Font UI Lab/Representation and Notification Explorer.py` | `Scripts/Font UI Lab/Representation and Notification Explorer.py` |
| `Scripts/Font UI Lab/Tabular Width Audit.py` | `Scripts/Font UI Lab/Tabular Width Audit.py` |
| `Scripts/Font UI Lab/UFO Roundtrip Inspector.py` | `Scripts/Font UI Lab/UFO Roundtrip Inspector.py` |
| `Scripts/Font UI Lab/Unicode and Glyph Order Explorer.py` | `Scripts/Font UI Lab/Unicode and Glyph Order Explorer.py` |
| `Scripts/Masters/Master Switcher.py` | `Scripts/Masters/Master Switcher.py` |
| `Scripts/Names/Glyph Browser.py` | `Scripts/Names/Glyph Browser.py` |
| `Scripts/Proof/Character Map.py` | `Scripts/Proof/Character Map.py` |
| `Scripts/Reports/Categories to XML Lib Key.py` | `Scripts/Reports/Categories to XML Lib Key.py` |
| `Scripts/Reports/Dump to Svg Path Commands.py` | `Scripts/Reports/Dump to Svg Path Commands.py` |
| `Scripts/Reports/Event Log.py` | `Scripts/Reports/Event Log.py` |
| `Scripts/Reports/Sidebearing Direction Marker.py` | `Scripts/Reports/Sidebearing Direction Marker.py` |
| `Scripts/Utilities/Find Font Files.py` | `Scripts/Tools/Find Font Source Files.py` |
| `Scripts/Utilities/Reference Image Viewer.py` | `Scripts/Tools/Font Reference Image Viewer.py` |
| `Scripts/Utilities/Reference Image Viewer App.py` | `Scripts/Tools/Font Reference Image Viewer.py` |
| `Scripts/Utilities/Text Holder.py` | `Scripts/Utilities/Text Holder.py` |

## 2026-11-24 — Earlier checkout

The v1.2.12 GitHub release contains the Issue 271 installer update. Documentation CI passed on `66cc665`. Native installer checks on macOS and Windows remain open.

The merged checkout passed 471 core and 204 Lessons tests together on arm64 Python 3.11, with 83.64% Lessons coverage and 18 Qt deprecation warnings. The separate Lessons coverage check at `66cc665` ran all 204 cases and reached 57.34% against its 80% gate.

The build pins fly-january 0.2.1. At `49d8cd3`, the committed site still has the same Git tree as the 0.1.1 build at `dc46782`. The last strict build stopped at the stylesheet hash check. The docs suite reported 47 passes and 13 failures against the retained inventory. Browser verification is open.

[TODO.md](TODO.md) lists the remaining integration, native and site checks. [lessons/TODO.md](lessons/TODO.md) tracks the packaged Lessons checks.
