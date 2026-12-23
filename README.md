---
this_file: README.md
---

# FontLab Python examples

These examples are for people learning to script FontLab 9. Read a script,
run it in FontLab and see how PythonQt widgets interact with a font. Some
examples edit fonts, so check the instructions first. For ready-to-use tools
for type designers, install [Scriptmix](https://github.com/fontlabcom/fontlab-python-scriptmix).

`Scripts/<Category>/*.py` supplies the Scripts menu. `examples/` contains
standalone teaching examples. `lessons/` is the separately packaged
`fontlab-python-lessons` runtime. The root Python project builds this
repository's documentation site, not the runtime package.

Read the [published documentation](https://code.fontlab.com/fontlab-python-examples/).

## Install

Open `install.vfpy` in FontLab 9 by double-clicking or dropping it onto FontLab.
The stub uses [fontlab-python-instamix](https://github.com/fontlabcom/fontlab-python-instamix)
to install the packages and menu scripts. It installs or updates Instamix to
version 1.0.21 or later when needed.
Restart FontLab after installation.

If you also use [Scriptmix](https://github.com/fontlabcom/fontlab-python-scriptmix),
update Scriptmix first and Examples second. Some scripts moved from Scriptmix
to Examples. If the installer reports a conflict with Scriptmix, update
Scriptmix and open this `install.vfpy` again.

Use FontLab's embedded Python 3.11 and supplied PythonQt. For the full menu,
install `fontlab-fly>=1.3.0`, `fontlab-fontlabapp>=1.2.45` and
`fontlab-python-lessons`.
Copy Layers From Font uses App’s Mask mode to copy outlines into embedded
masks while preserving the foreground, anchors and width.
Each script's Setup text states its requirements. Both Font Reference Image
Viewers can run with App 1.2.28. The Lessons `fonttools` extra installs
fontTools 4.59 or later for the GetGo outline pen and binary export lessons.

For manual menu installation, copy the desired category folders from `Scripts/`
into a FontLab Scripts location. Keep one category level and one copy of each
menu. The Lessons wheel includes its own menu copies. Never create another
QApplication, start an application event loop, or load PySide/PyQt in FontLab.

Open a font, choose a script in FontLab's Scripts menu, and follow its panel
instructions. Drawing demonstrations that use only sample geometry need no font.
Use Refresh after switching fonts or layers when the panel offers it.

## Menu categories

The catalogue contains **216 standalone menu scripts in 35 categories**.
Restored examples retain their original licences and credits.

- **Components:** paint badges with component and contour counts.
- **Contours:** nodes, slopes, handles and the TGlyph editor.
- **Desktop:** screen capture and tray notifications.
- **Designer:** polygon previews and contour construction.
- **Dialogs:** modeless dialog examples.
- **Drag And Drop:** draggable text, images, MIME inspection and puzzles.
- **Drawing:** QPainter techniques, paths, outlines and drawing surfaces.
- **Font UI Lab:** 18 examples combining Fontport and App widgets for glyphs,
  masters, kerning, feature text and UFO files.
- **Forms:** packaged glyph metrics form.
- **GetGo Fonts:** lessons using bundled licensed font fixtures.
- **Graphics:** graphics scenes, proof previews and visual demonstrations.
- **Insights:** ownership, callbacks, synthetic glyph models and worker queues.
- **IPC:** modeless local-socket fortune clients and servers.
- **Item Views:** directory trees, incremental loading, frozen columns and puzzles.
- **Labs:** filtering, trees, metrics, calendars, completion, drag and drop,
  proof composition, Unicode and review models.
- **Layouts:** flowing widget arrangements.
- **Main Windows:** text applications, recent files and multiple documents.
- **Masters:** switch masters from a modeless palette.
- **Models:** packaged glyph list and metrics models.
- **Multimedia:** painted text editor (no multimedia backend required).
- **Names:** browse glyph names, metadata and completion choices.
- **Network:** bounded local message, download and transfer demonstrations.
- **OpenGL:** raster and OpenGL painting surfaces.
- **Proof:** explore a reference font in a character map.
- **Reports:** inspect UFO categories, SVG path commands, events and sidebearings.
- **Rich Text:** calendars, order forms, syntax highlighting and editing.
- **Text:** text documents and proof drafts.
- **Threads:** cancellable fractal rendering and producer/consumer transfers.
- **Tools:** font inspection, naming, kerning and other font utilities.
- **Tutorials:** seven address-collection stages, from forms to vCard export.
- **UI Loading:** embedded forms with live controls.
- **Utilities:** keep proof text in a floating window.
- **Widgets:** reusable control demonstrations.
- **Windows:** font snapshot comparisons.
- **XML:** schema validation through QtXmlPatterns.

## Development

Run the menu tests outside FontLab. On Apple silicon, use arm64 Python 3.11,
full PySide6 and reviewed sibling App and Fly checkouts. Use a disposable clone
for this suite because the catalogue test regenerates Markdown.

```sh
EXAMPLES_APP_SOURCE="$PWD/../fontlab-fontlabapp/src/fontlabapp" \
  QT_QPA_PLATFORM=offscreen PYTHONPATH="../fontlab-fontlabapp/src:../fontlab-fly/src" \
  PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
  uv run --no-project --python cpython-3.11-macos-aarch64-none \
  --with pytest --with PySide6 python -B -m pytest -q -p no:cacheprovider tests
```

The App checkout needs its reachable release tags for the viewer floor check.
For an App checkout elsewhere, adjust `EXAMPLES_APP_SOURCE` and `PYTHONPATH`.

Run `./build.sh` to regenerate the menu catalogue and build `docs/`.
It creates a Python 3.13 environment, installs the
[hash-locked dependencies](src_docs/requirements.txt), including fly-january
0.4.0, and runs ProperDocs in strict mode with
[src_docs/mkdocs.yml](src_docs/mkdocs.yml). Use `./build.sh --offline` when
Python 3.13 and the packages are cached. The site uses remote theme assets.
Use `./build.sh --serve` for a local preview. These checks cover source and
docs. Native FontLab behaviour requires a separate check.

## Licence

First-party examples use [Apache-2.0](LICENSE-APACHE-2.0). Restored examples
retain their individual SPDX and attribution headers; MIT and BSD examples
keep their own terms. See [NOTICE](NOTICE) and [lesson provenance](lessons/provenance/)
for credits. Bundled fonts retain their own licences and licence texts.
