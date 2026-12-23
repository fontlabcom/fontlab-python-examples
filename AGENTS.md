---
this_file: AGENTS.md
---

## Current scope

Issue 280 prepares the 1.2.14 release. Issue 123 remains paused. The qualified Issue 207 isolated candidate is separate from canonical source, installed artifacts, native acceptance and publication. Reconcile that candidate with later work before integration. Issue 210 specifies future architecture; Issue 211 retains unfinished follow-up checks. Retained dated receipts describe their original source and acceptance surface only.

The 2026-11-05 documentation review inspected `7de2bf9120af`. This is a dated source observation, not an installed or native acceptance claim.

Keep all lesson, original-source and destination-hash contracts while updating examples for reviewed App/provider migrations.

Qualify the installed cohort, actual owned native workflows, whole-font/history, window priority and save/reopen; keep site and runtime acceptance separate.

## Organization and checks

`Scripts/` contains menu examples. `examples/` contains standalone examples.
`lessons/` is a separate runtime distribution with candidate tests. `tests/`
covers menus, provenance and behaviour. The site uses `src_docs/` and
`tests_docs/`. The catalogue generator rewrites `src_docs/md/current/` and
updates the menu count in `src_docs/md/index.md`. The rendered site is in `docs/`.

See README Development and the commands below for the arm64 Python 3.11 menu
and offscreen Lessons tests. Prepare the separate Python 3.13 hash-locked docs
environment before running `tests_docs`. Use real reviewed App artifact versions, never pretend build metadata.

# FontLab Python examples

## Owner priority: functional progress first (2026-11-15)

Future agents must make large, swift advances in working functionality. Prioritize visible user problems and useful, coherent feature increments. This instruction sets the work order and supersedes older requirements to complete exhaustive testing or build test infrastructure before ordinary implementation.

Keep packages coherent and compatible. Check shared APIs, imports and lazy aliases, data formats, dependency direction, object ownership and lifetime, installers, launchers and examples. Update affected providers and consumers together; preserve existing supported behavior and avoid dependency cycles.

During implementation, use the smallest meaningful smoke checks and focused regression tests for the changed behavior and affected package boundaries. Detailed testing, exhaustive coverage, broad performance studies and full acceptance matrices can follow in a later testing pass. Do not let test harnesses, sandbox/supervisor design, repeated unchanged suites, evidence machinery or review paperwork become the main project. Build such infrastructure only when a concrete functional defect or necessary safety constraint requires it.

Record deferred checks and known limits plainly. Do not call untested native, installed or published behavior verified. Keep existing mandatory delivery hooks, preservation rules, licence/privacy obligations, repository exclusions and explicit native/publication holds intact. When one action is held, continue other authorized functional work instead of expanding unrelated infrastructure.

Choose the next substantial useful feature or shared fix and carry its affected providers and consumers together. Timebox supporting investigation; once focused checks establish a usable increment, continue functionality work. Queue detailed testing for a later pass with its concrete remaining checks instead of letting test infrastructure displace product delivery.

## Live font testing in FontLab (owner instruction, 2026-11-10)

Test, verify and edit in the font that is open in FontLab 9. Don't hold back
because the owner might be working on it. Just work in it. If no font is open,
open a VFJ from `~/Desktop` first (File > Open, or `fontlab.flPackage(path)`
and `flWorkspace.instance().addPackage`). Those VFJs are for agents. Add glyphs,
kerning pairs, elements, contours, masters or anything else the test needs,
and save the files when that helps. This replaces older rules that required an
empty FontLab session or forbade editing open fonts. `fl-native.sh --mutating`
now runs with fonts open (`FL_REQUIRE_EMPTY=1` restores the old check). The
serialized lock still applies: one native run at a time. Don't quit or restart
FontLab, and don't close fonts from Python, because that has crashed the host.

Provide useful FontLab menu examples and a separately packaged Lessons runtime.

## Runtime and shared code

- Target embedded Python 3.11 arm64. Request `--python cpython-3.11-macos-aarch64-none`; plain `3.11` can select x86_64.
- Keep `Scripts/<Title Case Category>/*.py` one level deep. Read each Setup line for its App minimum.
- General UI and native FontLab helpers belong in `fontlabapp`. `fontport` is fontParts/UFO only; `glyport` is Glyphs.app compatibility only. Scripts use App through `fly.ap`.
- Teach canonical domain imports, such as `fly.ap.core.scripting` and
  `fly.ap.glyphs.catalog.model`. Fontport editors live in `fly.ap.fontui`.
- Check API path migrations against the reviewed App alias table.
- The root project is documentation-only and requires Python 3.12+. Runtime packaging is in `lessons/pyproject.toml`.

## Checks

Run from the root with a writable uv cache. Use reviewed App and Fly checkouts
for tests that load their sources, and retain the App release tags for the
viewer minimum check. Use a reviewed Scriptmix checkout for migration
compatibility checks. Use a disposable clone for tests that regenerate the
catalogue. Run the menu, Lessons and docs suites in separate environments.

```sh
export PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
export EXAMPLES_APP_SOURCE="$PWD/../fontlab-fontlabapp/src/fontlabapp"
QT_QPA_PLATFORM=offscreen PYTHONPATH="../fontlab-fontlabapp/src:../fontlab-fly/src" \
  uv run --no-project --python cpython-3.11-macos-aarch64-none --with pytest --with PySide6 \
  python -B -m pytest -q -p no:cacheprovider tests
uv run --no-project --python cpython-3.11-macos-aarch64-none --with ruff ruff check --no-cache Scripts
export EXAMPLES_LEGACY_API_SOURCE="$PWD/../legacy-api-28bc505"
QT_QPA_PLATFORM=offscreen uv run --no-project --python cpython-3.11-macos-aarch64-none --with PySide6-Essentials --with pytest --with pytest-cov --with fonttools python -B -m pytest -p pytest_cov --confcutdir lessons/candidate_tests/models_candidate -q -p no:cacheprovider lessons/candidate_tests/models_candidate --cov=lessons/src/fontlab_python_lessons --cov-branch --cov-fail-under=80
PATH="$PWD/.docs-venv/bin:$PATH" .docs-venv/bin/python -B -m unittest discover -s tests_docs -p 'test_pipeline_*.py' -v
PATH="$PWD/.docs-venv/bin:$PATH" .docs-venv/bin/python -B -m pytest -q -p no:cacheprovider tests_docs
```

Docs pipeline tests use the prepared Python 3.13 `.docs-venv` and exact
`src_docs/requirements.txt`. The full `tests_docs` command also requires pytest.
Lessons namespace tests need the reviewed read-only legacy API checkout.
Use external `--basetemp` and `COVERAGE_FILE` paths for disposable output.
The lint command covers menu scripts only. Historical source archive audits
are opt-in. The docs pipeline checks current legal files and generated asset
bytes in a disposable Git fixture. Current-file checks must remain mandatory.

## Applicable host limits

- PythonQt widgets and item models are in `PythonQt.QtGui`; there is no QtWidgets. QObject is in `PythonQt.private`. Never load PySide/PyQt or create QApplication in FontLab.
- Keep entrypoints lazy: `run_python` has a five-second deadline. A client timeout does not stop host code; long callbacks need an internal deadline and cancellation.
- Native instances reject new Python attributes; subclass fields must not shadow native methods. Call protected event handlers on the native class explicitly, not through `super()`.
- Bind the sender in the callback; `self.sender()` can be None. Wrap native slots to consume signal arguments. Do not mix native-slot and bound-method receivers on a signal that will be disconnected.
- Disconnect owned callbacks before widget deletion. Keep explicit owners through close, failure and queued callbacks. Always end QPainter in `finally`; escaping paint exceptions can crash the host.
- Never negate a QPoint wrapper; negate its components. `bytes(QByteArray)` fails; use `.data()`. Avoid generic native-property reads: an unloaded QSvgRenderer's `currentFrame` can crash.
- Selection writes need a verified active Font window. Successful selection reads do not prove write safety.
- Use public App writers and history helpers. Undo notifications need affected layers and glyphs in one list. Never notify auto layers; that can rebuild unrelated composites.
- Native getters and UpdateAll can change caches and later modification dates. Check the whole font across repeated operations; never clear global update queues to hide a difference.
- Layer role flags are boolean properties, not methods. Clones can lose notes and raw node flags. Verify saved/reopened node types and topology, not coordinates alone. Pass absolute save paths.

## Native proof and safety

Offline tests, offscreen Qt, imports and wheel builds are not native proof.
Qualify installed artifacts in FontLab on owned fonts and widgets. Record the
host build and actual module paths; canonical editable installs can shadow a
worktree. Prove complete font preservation, Apply/Undo/Redo and save/reopen.
Mutation checks need a dedicated no-document session and a restart afterward.
Never mutate user-open fonts, preferences or Output content.

Work only in the requested worktree. Do not change branches, index, refs or
commits without explicit authorization. Do not edit sibling or canonical
checkouts, private source corpora, live installs or the `fontlab-user-folder`
symlink. The owner manages editable installs into FontLab. Retain historical
path/hash records; do not execute or ship archived bodies. Put disposable files
outside the repository and preserve existing owner work.

## Milestones and delivery

Read [PLAN.md](PLAN.md), [TODO.md](TODO.md) and [WORK.md](WORK.md) before work.
Make the smallest complete MVP for one named acceptance task. Find all callers,
tests, fixtures, exports and documentation first. Use graph impact before source
symbol edits; confirm stale or unknown graph results against current source.
Keep product work in isolated successors and preserve the owner's checkout.

Run this repository's exact checks and the unchanged 80% gate for each complete
changed production module. Use an independent review before a milestone commit.
Under the current owner task, commit and push reviewed, passing milestones;
verify remote heads rather than inferring delivery from local tracking refs.
Before main integration, reconcile concurrent work and all consumers, run graph
change analysis and repeat the required acceptance on the combined source.

Before removing obsolete branches or files, prove integration, retain recoverable
unique work and check fresh owner/worktree attachments. Preserve sealed reports,
licences, archives and private data. Do not rewrite history by implication.
Remove verified completed work from PLAN/TODO and record scoped evidence in
CHANGELOG. Keep implemented-only native/artifact checks open in TODO. Issue 123
remains paused; no instruction here authorizes driving the owner's FontLab,
installing into its user folder or publishing a site.

## Public site qualification

Retain the complete menu catalogue and Lessons guides. Source identity links and hashes must remain exact. Keep authored retained guides outside generated `docs/`. Use `./build.sh` for the strict Python 3.13 build. Configure fly-january 0.4.0 or later (remote theme assets) and its FontLab chrome in `src_docs/mkdocs.yml`. Independent source/privacy/legal review, actual main CI, immutable generated-output verification, settings readback and live browser checks remain required. The locked distribution and generated asset inventory is in `src_docs/md/assets/current-docs-inventory.json`. The transitive browser licence review remains open.

## Integration rounds

After each round of important changes, integrate it into `main` and upstream:
fetch `origin/main`, build the change on top of it in an isolated branch or
worktree, and resolve conflicts by keeping both our work and teammates' work.
Never discard upstream commits, and never force-push. Run the repository's
checks on the merged result, then push to `origin main`. Record the change in
CHANGELOG.md, move verified-solved TODO.md items into CHANGELOG.md, update
PLAN.md, and continue with the next TODO.md item until the list is clear.
`install.vfpy` is shared: keep it byte-identical in every installer repository.

## Agent workflow (Issue 250, 2026-11-10)

- Plan with `superpowers:subagent-driven-development`: one fresh implementer per task, a separate read-only reviewer, then the controller runs the gates and commits.
- Send bulk, well-specified work to Codex via the `codex-delegate` skill (`node ~/.agents/skills/codex-delegate/scripts/relay.mjs --brief BRIEF --cd WORKTREE`, in the background). Use `claude-delegate` or `cursor-delegate` for second opinions or independent lanes. Delegates never commit, push or tag.
- Work in a fresh worktree of `origin/main` on the workspace data volume; never pull, switch or reset the owner checkout. Merge `origin/main` again before pushing, keep both sides' CHANGELOG/PLAN/TODO entries, rerun the full suite, lint and graph change analysis, push through the pre-push hook where one is installed (never force), verify the remote SHA and the CI run where a workflow is configured. Held private Pages operations (workspace D41) stay held.
- Release: tag the next semver above the latest tag and publish a GitHub release. Install released, gated packages into `~/Library/Application Support/FontLab/FontLab 9/` and test live in FontLab 9. This owner route (Issue 250) supersedes, for released packages only, every older line in this guide that forbids installing into the FontLab user folder or its site-packages, owner-managed editable installs, or starting FontLab for a live test (the owner's canonical editable checkouts themselves stay owner-managed): record the previous installed distribution first so it can be restored, and never touch FontLab preferences (owner fonts and documents: see live font editing below); native work goes through the workspace `verification/issue-104/fl-native.sh` gate.
- Documents: CHANGELOG holds verified completed work; TODO only open or to-verify items; PLAN the major remaining changes; WORK.md the current round only (older WORK bytes are archived on the owner's workspace data volume, not public).
- Native defects: issues at github.com/fontlab/fl; fixes as pull requests to fontlab/Proteus, fontlab/FontGate or fontlab/pyfontgate. Never commit to the local C++ snapshot.
- Older "work directly" or "no delegation" lines in this guide are superseded by this section (Issue 250).
- Live font editing (owner, 2026-11-10; workspace D44): test, verify and edit the font open in FontLab 9, and do not stop because the owner might be working in it. Open a VFJ from `~/Desktop` first (those files are for agents), then add glyphs, kerning pairs, elements, contours, masters or whatever the test needs, and save them freely. This supersedes, for live testing, every older line here that forbids mutating owner fonts or documents or requires owned fixtures only. FontLab preferences, Output folders and global update queues stay untouched. Keep the serialized host lock (`fl-native.sh`, one native run at a time; `--mutating` now allows open fonts); do not quit or restart FontLab and do not close fonts from Python, which has crashed the host.
