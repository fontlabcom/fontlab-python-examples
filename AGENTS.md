---
this_file: AGENTS.md
---

# FontLab Python Examples: guide for changes

This repository has teaching examples for FontLab 9: 216 menu scripts in 35 categories, standalone examples, and the separate runtime package `fontlab-python-lessons`.

## Owner priority: functional progress first (2026-11-15)

Future agents must make large, swift advances in working functionality. Prioritize visible user problems and useful, coherent feature increments. This instruction sets the work order and supersedes older requirements to complete exhaustive testing or build test infrastructure before ordinary implementation.

Keep packages coherent and compatible. Check shared APIs, imports and lazy aliases, data formats, dependency direction, object ownership and lifetime, installers, launchers and examples. Update affected providers and consumers together; preserve existing supported behavior and avoid dependency cycles.

During implementation, use the smallest meaningful smoke checks and focused regression tests for the changed behavior and affected package boundaries. Detailed testing, exhaustive coverage, broad performance studies and full acceptance matrices can follow in a later testing pass. Do not let test harnesses, sandbox/supervisor design, repeated unchanged suites, evidence machinery or review paperwork become the main project. Build such infrastructure only when a concrete functional defect or necessary safety constraint requires it.

Record deferred checks and known limits plainly. Do not call untested native, installed or published behavior verified. Keep existing mandatory delivery hooks, preservation rules, licence/privacy obligations, repository exclusions and explicit native/publication holds intact. When one action is held, continue other authorized functional work instead of expanding unrelated infrastructure.

Choose the next substantial useful feature or shared fix and carry its affected providers and consumers together. Timebox supporting investigation; once focused checks establish a usable increment, continue functionality work. Queue detailed testing for a later pass with its concrete remaining checks instead of letting test infrastructure displace product delivery.

## Layout

| Path | Content |
| --- | --- |
| `Scripts/<Category>/*.py` | Menu scripts, one folder level deep. |
| `examples/` | Standalone examples. |
| `lessons/` | The `fontlab-python-lessons` package with its own `pyproject.toml`, tests, provenance and font fixtures. |
| `tests/`, `tests_docs/` | Tests of the menus and sources, and of the site. |
| `src_docs/` | Source of the site. `current_menus.py` writes `src_docs/md/current/` and the menu count in `src_docs/md/index.md`. |
| `docs/` | Generated site. Do not edit by hand. |

The root project builds only the documentation and needs Python 3.12 or later. Keep authored guides outside `docs/`.

## Rules for examples

- Target the Python 3.11 (arm64) of FontLab. Request `--python cpython-3.11-macos-aarch64-none`: plain `3.11` can select an Intel Python. The Setup line of each script gives its App minimum.
- General UI and native helpers belong in `fontlabapp`. Fontport is only for fontParts and UFO code, Glyport only for Glyphs.app code. Scripts use App through `fly.ap`, with current paths such as `fly.ap.core.scripting` and `fly.ap.glyphs.catalog.model`. Check path changes against the alias table of App.
- Example windows use the `FlyWidget` layout of App. `script_window` in the lessons package keeps one window for each script. `draft_window` keeps a text draft open until it is exported or discarded.
- The docstring of a script is the text of its page. Names of buttons and tabs in it must match the window.
- The README lists every category and the number of scripts; a test compares them.
- Keep the hashes and licences of the lessons, original sources and destinations. **Do not reformat the 26 GetGo menu scripts or `manifest.json`**: they are pinned by hash. Do not run or ship archived sources.
- Tests that load App need its release tags, for the check of the viewer minimum. Use real App versions, never invented build metadata.

## Checks

Put the App, Fly and Scriptmix checkouts beside this one. Use a disposable clone, because a test writes the catalogue again. Run the menu, Lessons and site tests in separate environments.

```sh
export PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
export EXAMPLES_APP_SOURCE="$PWD/../fontlab-fontlabapp/src/fontlabapp"
QT_QPA_PLATFORM=offscreen PYTHONPATH="../fontlab-fontlabapp/src:../fontlab-fly/src" \
  uv run --no-project --python cpython-3.11-macos-aarch64-none --with pytest --with PySide6 \
  python -B -m pytest -q -p no:cacheprovider tests
uv run --no-project --python cpython-3.11-macos-aarch64-none --with ruff ruff check --no-cache Scripts
```

Lessons, with a read-only checkout of the older API at commit `28bc505`:

```sh
export EXAMPLES_LEGACY_API_SOURCE="$PWD/../legacy-api-28bc505"
QT_QPA_PLATFORM=offscreen uv run --no-project --python cpython-3.11-macos-aarch64-none --with PySide6-Essentials --with pytest --with pytest-cov --with fonttools python -B -m pytest -p pytest_cov --confcutdir lessons/candidate_tests/models_candidate -q -p no:cacheprovider lessons/candidate_tests/models_candidate --cov=lessons/src/fontlab_python_lessons --cov-branch --cov-fail-under=80
```

Site, with Python 3.13 and `src_docs/requirements.txt` (the second command also needs pytest):

```sh
./build.py
PATH="$PWD/.docs-venv/bin:$PATH" .docs-venv/bin/python -B -m unittest discover -s tests_docs -p 'test_pipeline_*.py' -v
PATH="$PWD/.docs-venv/bin:$PATH" .docs-venv/bin/python -B -m pytest -q -p no:cacheprovider tests_docs
```

Use `--basetemp` and `COVERAGE_FILE` paths outside the repository. Every push to `main` builds the site. Source links and hashes must stay exact. The inventory of packages and browser files is `src_docs/md/assets/current-docs-inventory.json`; the licence review of the browser files is still open.

## FontLab traps

- PythonQt widgets and item models are in `PythonQt.QtGui`; there is no QtWidgets. QObject is in `PythonQt.private`. Never load PySide or PyQt and never create a QApplication in FontLab.
- Keep entry points short: `run_python` stops waiting after five seconds, but the code in FontLab goes on. Long callbacks need their own deadline and a way to cancel.
- Native objects refuse new Python attributes, and a subclass field must not hide a native method. Call protected event handlers on the native class, not through `super()`.
- Bind the sender in the callback; `self.sender()` can be None. Wrap native slots so that they take the signal arguments. Do not mix native slots and bound methods on a signal that you will disconnect.
- Disconnect callbacks before you delete a widget. Keep the owner alive through close, failure and queued callbacks. End QPainter in `finally`: an exception in a paint event can crash FontLab.
- Never negate a QPoint wrapper; negate its components. `bytes(QByteArray)` fails; use `.data()`. Do not read native properties in bulk: `currentFrame` of an unloaded QSvgRenderer can crash.
- Writing a selection needs an active Font window. A successful read does not prove that a write is safe.
- Use the public App writers and history helpers. An Undo notification needs the layers and glyphs in one list. Never notify automatic layers: that can rebuild other composites.
- Native getters and UpdateAll can change caches and later modification dates. Compare the whole font over repeated operations. Never clear a global update queue to hide a difference.
- Layer role flags are properties, not methods. Clones can lose notes and node flags. Check node types and topology of the reopened font, not only coordinates. Save with absolute paths.

## Live tests in FontLab (owner instruction, 2026-11-10)

- Test, verify and edit in the font that is open in FontLab 9, also when the owner might be working on it. If no font is open, open a VFJ from `~/Desktop` first (File > Open, or `fontlab.flPackage(path)` and `flWorkspace.instance().addPackage`). Those files are for agents. Add what the test needs and save when that helps.
- One native run at a time. The workspace has a shared lock for this.
- Do not quit or restart FontLab. Do not close fonts from Python: that has crashed the host.
- Never touch FontLab preferences, Output folders or global update queues.
- Do not open modal dialogs from remote scripts. A client timeout does not stop code in FontLab: give long work its own deadline.
- FontLab 9.2.9835 never frees the strings and `fl*` objects that its getters return to Python (fontlab/fl#8772). In a loop over a whole font read names, Unicode values and layers from `package.fgPackage` and `fgGlyph.layers`. Exception: FontGate cuts the location off a layer name (`Brace:wt=400` becomes `Brace`), so never use its layer names to find such layers: read those names from `flGlyph.layers`. Watch the memory of FontLab during live runs.
- Never call a native constructor (`fgSymbol`, `fgGlyph`, `fgLayer`, `fgShape`, `fgContour`, `fl*`) with arguments that are not proven in the C++ source. A wrong call can crash FontLab and lose unsaved work.
- Report FontLab, FontGate, pyfontgate and Proteus defects only as issues in github.com/fontlab/fl, with a small example and without private data. Do not open pull requests there and never commit to the local C++ sources.

Record the FontLab build and the module paths that were loaded: an editable install can hide a worktree. Check the complete font, Apply, Undo and Redo, and the saved and reopened file.

## Changes and delivery

- Read [PLAN.md](PLAN.md) and [TODO.md](TODO.md) first. Make the smallest complete change. Find all callers, tests, fixtures, exports and documentation that it affects. Use graph impact before you edit a symbol, and check stale, empty or unknown graph results against the source.
- Work in an isolated clone or worktree of a fresh `origin/main`. Never pull, switch, reset or clean the owner's checkout. Preserve the owner's branches, index, edits, tags, archives, sealed records and private data. Do not edit sibling repositories, private source collections or `fontlab-user-folder`.
- One writer per worktree. A different person or agent reviews, read-only. Delegation is allowed (`superpowers:subagent-driven-development`, `codex-delegate`, `claude-delegate`, `cursor-delegate`). Delegates never commit, push or tag.
- Do not change branches, the index, commits or tags, and do not publish, without a current request. For reads use `GIT_OPTIONAL_LOCKS=0 git --no-optional-locks`.
- Before you commit: run the checks above, get an independent review, and run graph change analysis. Stage only the reviewed files. Keep 80 % coverage for each production module that you change. Never weaken a test, a skip or a coverage limit to get a pass.
- Before you push: fetch and merge `origin/main`, keep the valid work of both sides, and run the checks again on the result. Never discard upstream commits, never force-push and never rewrite history.
- Keep the installed pre-push hook active. Never use `--no-verify` or an API ref update to get around it. It needs a clean tree and does not run `tests_docs`. After the push verify the remote SHA and the CI runs of that commit.
- Release with `./publish.py`. It tags the next version and waits for the documentation build. Every pushed `vX.Y.Z` tag tests the Lessons package, makes a GitHub release with its wheel and sdist, and uploads them to PyPI. The site project is not a package. Release App and Scriptmix first when the examples need them.
- The published site is a separate check: Pages settings, routes, light theme and licences.
- Install only released packages into the FontLab user folder, and record the installed version first so that it can be restored. The owner manages editable installs.
- Remove a branch or file only after you prove that its work is in `main`, that it can be restored, and that no worktree uses it. Deleting an archive needs the owner's confirmation.
- CHANGELOG has verified, finished work. TODO is a flat list of open items. PLAN has the larger remaining work. After a change is in `main`, move the finished items to CHANGELOG and go on with the next TODO item. Record only what you checked: offline tests, stubs, standalone Qt and wheel builds do not prove behaviour in FontLab, an installation or a release.
- `install.vfpy` comes from Instamix and is the same file in every repository that has it. Keep it byte-identical.
- Do not run a formatter over the repository. Some files are generated or pinned by their hash.
- Put temporary files outside the repository. Never publish credentials, private configuration or machine paths. Keep all licence texts and credits.
- Issue 123 stays paused. The FontLab scripts and the zone and master work reserved by decision D31 stay reserved.
