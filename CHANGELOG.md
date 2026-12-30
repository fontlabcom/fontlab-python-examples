---
this_file: CHANGELOG.md
---

## 1.2.19 — 2026-12-30

- The Lessons package is now on PyPI as `fontlab-python-lessons`. Each `vX.Y.Z` tag uploads it with Trusted Publishing.
- The release first runs the Lessons tests on Python 3.11 to 3.14.

## 1.2.18 — 2026-12-30

- `publish.py` waits for a documentation run that GitHub lists after the release run, and says so when it found none. Before, it could report success while that run failed.

## 1.2.17 — 2026-12-30

- The GitHub release now contains the wheel and sdist of the Lessons package.
- Every pushed `vX.Y.Z` tag now makes the GitHub release.
- `build.py`, `release.py` and `publish.py` replace the shell scripts in the root folder. `publish.py` waits for the documentation build and the release.

## 1.2.16 — 2026-12-24

- Documentation only. The install pages say how to get FontLab App 1.2.45
  while PyPI has an older version, and that the Lessons package comes from
  this repository. The Lessons guide gives the current requirements.
- Shorter README, TODO, PLAN and AGENTS. Changelog entries stand under the
  release that shipped them.
- Checked 1.2.14: the GitHub release exists and the Documentation run of
  commit `a49af0b` passed.

## 1.2.15 — 2026-12-23

- Requires FontLab App 1.2.45 or later.
- The example windows, the lessons and the labs use the new window of FontLab App. New lesson modules: `script_window` (one window for each script) and `draft_window` (text drafts that ask before they are lost).
- Node Slope And Handles asks for a preview before it applies.
- Em Star draws in the current layer again.
- Copy Layers From Font lists fonts by file name and previews the glyph that will change.
- Escape closes the script windows; a draft that is not exported stays open.
- Return in Glyph Name Filter filters the list. It never changes the selection in the Font window.
- Refresh in Stem Blend keeps the layers and the angle that you chose. Refresh in Node Table keeps edited cells; Revert Edits drops them.
- The Scaffold Wizard clears its source when you change a name. Event Log stops the old log before a new one starts. Path Problem Report stops its scan after any error.

## 1.2.14 — 2026-12-23

- The installer now updates Instamix to 1.0.21 or later, which never deletes the user's own links or folders.

### 2026-12-23 — Issue 280 T56 — Event Log and catalogue links

- **Reports > Event Log** opens in a new FontLab session. It used the App
  dialog helpers without importing them, so it failed unless another script had
  loaded them. A test starts it in a fresh Python process.
- The home page of the documentation takes the number of menu scripts from the
  build. It said 100; there are 216.
- 313 links in the retained catalogue pointed to the deleted `ports/` folder.
  They now point to commit `15243e6`, the last one with these files. Four other
  links named files that were never written; they are plain text now.
- The README says to update Scriptmix first and Examples second.
- The Event Log regression uses a simulated host (`382ce00`). The catalogue
  and site were rebuilt in `c49a264`.
- Updated the Scriptmix Open Contours path in the catalogue (`d1f1dfe`).
  The rebuild restored the old path from the script's docstring. The
  corrected path appears in [the collections guide](src_docs/md/collections.md).

### 2026-12-23 — Issue 280 T52 — Pinned GetGo files restored

- v1.2.13 reformatted 26 GetGo menu scripts and the packaged GetGo
  `manifest.json`, so they no longer matched the recorded SHA-256 values. The
  recorded bytes are in Git history (`cd149b5`, `26f4579`, `c0f9223`) and are
  restored. Only quotes and indentation differed. Do not format these files.

Restoration: `f2f05e2`.

### 2026-12-23 — Issue 280 T14b — Copy Layers From Font

- Mask mode now uses App's shared panel for FontLab 9.2 embedded masks.
  Copying outlines preserves the destination foreground, anchors and width.
  Separate service masks stay untouched.
- Raised the menu installer requirement to App 1.2.44. Ten focused checks
  passed. The [full suite](WORK.md) retained its 14 known failures.

Mask mode and installer floor: `20bf6fd`.

### 2026-12-23 — Scriptmix teaching examples

- Added 28 scripts including 18 Font UI Lab examples. The catalogue now lists
  216 scripts in 35 categories. The existing Tools finder and viewer cover
  the other three inventory rows. [Menu destinations](WORK.md#scriptmix-menu-destinations)
  lists all 31 paths.
- Preserved upstream credits and added 102 tests covering menu dispatch,
  panel construction, lazy imports and shared App entry points.
- Updated both Font Reference Image Viewer Setup lines to App>=1.2.28.
  All four viewer floor tests passed against the sibling App release tags,
  including the shortcut fix and both viewer entry points.

Scriptmix menu import and viewer Setup changes: `8c6f264`.

### 2026-12-14 — Documentation output

- Rebuilt the generated site after v1.2.13 (`0da5194`).

## 2026-11-19 — Viewer App release history

The Image Viewer App floor test checks releases reachable from the maintained
App checkout's HEAD. The App 1.2.28 floor is verified with retained pre-squash
tags present. The host and documentation suites pass.

## 2026-11-18 — Issue 271 installer source alignment

The generated installer matches the reviewed Instamix 1.0.18 template: it requires
conflict preflight support, selects compatible local wheels and reports completed
work before an installation failure. Exact reviewed-template byte parity and import-sentinel/wheel-order smoke checks pass. No repository-specific installer test was selected.
Consumer integration, released archives and native execution remain separate checks.

## 1.2.13 — 2026-12-14

- Switched the documentation site to fly-january 0.4.0 or later (remote theme assets).
- The documentation build requires fly-january 0.3.0 or later.
- Task 7 shipped the reviewed changes in GitHub releases Echopy v1.1.19, Examples v1.2.8 and Python Docs v1.2.9 (Issue 258 release ledger).
- Issue 271 landed in `66cc665`. Docs and Pages runs 44418016214 and 44418015577 passed. Both v1.2.12 source archives match all 1,257 tagged files, including the installer.
- All 188 catalogue source links and SHA-256 values match their immutable Git blobs (scripts at `e5f81a2`, catalogue refreshed in `49df921`, checked 2026-11-24).
- Added a regression check for Node Table selection rollback (`85dda66`).
- Made the collections count check independent of line wrapping (`85dda66`).
- The historical retirement ledger recorded the upstream source's SPDX expression in `retired_sources[].license` (`a765886`).
- Scale With Stem Compensation created three layers and reported the expected refusals on FontLab 9.1.9813 (Issue 258 N1).
- Stem Blend passed the native integer-snap retest on FontLab 9.1.9813. The merged Stem Blend fix and host coverage are in `e5f81a2` and `5b14c23` (Issue 258 N1).
- The App Node Table refreshed after native Undo/Redo on FontLab 9.1.9813 (App `0450641`, Issue 258 N1).
- Site now uses the fly-january 0.2.1 theme (chrome: fontlab).
  The pin applies to the build. At `49d8cd3`, the committed site still matches the 0.1.1 output at `dc46782`.

## 1.2.10 — 2026-11-17

- `install.vfpy` is now the stub from fontlab-python-instamix 1.0.15. It replaces an
  installed instamix older than 1.0.13 and puts the old copy back if the upgrade
  fails; linked checkouts and local builds are kept. A download that fails for
  lack of root certificates (FontLab 9 for macOS) is retried with the system curl.

## 1.2.8 — 2026-11-17

- Fixed `tests/test_image_viewer_app_floor.py`: the public App history now starts at v1.2.28, so `DECIDED_FLOOR` is `1.2.28` (the oldest release tag that provides the viewer API). Earlier floor 1.2.4 is no longer provable from tags.
- Task-list cleanup (Issue 258). Closed in TODO: the shared-installer rows (installers are the fontlab-instamix stub; latest release v1.2.7, main at b281fcc with Docs and Pages green) and generic orchestrator/integration/provenance boilerplate, now deprioritised at the end of TODO.md. Added the Task 7 release/install/live-test row and a prioritised next-steps list.
- Carried the owner's uncommitted 2026-11-14 "Functional work order" additions (PLAN section, TODO row, WORK note) from the owner checkout; AGENTS.md already had the owner-priority section on origin. Guidance only; no runtime or native result.
- Task 6c: add 166 offscreen behavioural coverage tests without production or
  coverage-gate changes. All 128 changed production modules reach >=80% combined
  coverage with zero exclusions; all 111 listed gaps resolved. Full CPython 3.11
  pytrace suite: 461 passed in 15.75s. Exact uv
  resolution blocked by sandbox cache/DNS; measured with installed dependencies.
  Per-module table: workspace evidence `WORK/issue257/task-6c/report.md`.
- Task 6b: restore 66 more permissive historical examples (62 Apache-2.0,
  four MIT), resolving 52 erroneous category exclusions and 14 erroneous module
  exclusions. Retain 58 evidence-based capability skips; no GPL copied.
  Catalogue: 188 menus. Preserve attribution, modeless ownership and saved output;
  add focused restoration regressions and repair paint/tray callback handling.
  Full CPython 3.11 fallback suite: 295 passed. Exact uv gate blocked by cache/DNS;
  native, installed, hardware GL and socket exchange checks remain unverified.
  Complete inventory and evidence: `.task6b-report.md`. No commit/push/tag.
- Task 6: removed historical ledger machinery and 48 compatibility launchers;
  retained current functional tests and added whole-tree compile smoke coverage.
  Restored 39 permitted-license visual demos and added 22 QPainter/graphics demos.
  Core CPython 3.11 checks: 218 passed; focused docs checks: 16 passed. Offline
  locked build blocked by missing Babel cache; FontLab-native behavior unverified.
  Full local report: `task-6-report.md`. No delivery or native acceptance claimed.
- `install.vfpy` is now the short fontlab-instamix stub. It installs
  fontlab-instamix from PyPI when it is missing, then installs this checkout from
  its `[tool.fontlab-install]` table. The large legacy installer is gone.
- README describes the stub install.

## 2026-11-15 — Shared installer source alignment

Copied the reviewed shared installer exactly: dependency constraints and managed origins remain protected; inactive conditional dependencies are filtered before sibling execution in the resolver target Python. FontLab imports remain standard-library-only. Package identity, runtime APIs, dependency declarations, scripts, bundles and legal files are unchanged. The docs root remains non-package; its existing scripts/curated and nested-package distribution contracts are unchanged.

Focused checks: 1 passed in 0.02s. This qualifies the local source candidate only. Independent review, combined-main/full delivery gates, genuine release/downloads, installed provider closure and admitted FontLab/native workflows remain separate. No owner-folder installation or native operation ran.

## 2026-11-14 — Guarded documentation repair delivered

- Independent source/controller/final delivery reviews accept source
  `fb4cce48c1df2676c0ea52d6428c586f905d84a6` through the unchanged normal hook
  and successful exact-source Documentation 43540339178 and pin-freshness
  43540339165\. Generated child main `039c3d06c42bc0fc5c8febaa1118645edaf96ace`
  changes only the two sitemap files; the qualification log binds this lineage.
- Full manual checks retain 2,719 runtime passes/99 existing skips, 58 docs
  passes, exact ordered IDs/results, 313-file strict parity and Lessons 95.989%
  combined coverage without exclusions. Target lint passes; 72 inherited Scripts
  findings remain. The actual hook separately passed core 2,013/96 and derived
  498/7 after a retained missing-Pens prerequisite failure and genuine Pens 1.0.5
  setup. Its individual IDs were not captured; no extra-skip mapping is claimed.
- The successful-push source/Pens raw indexes remain FAILED, writers UNKNOWN;
  the author alternate-index write-tree interval remains NOT RAW-PRESERVED.
  The conformance-label error and reviewed correction remain retained evidence.
  Named 1,084-file canonical and 29-reference endpoint checks are bounded.
- Existing public Pages success is workflow metadata, not browser acceptance.
  Native, provider, graph completeness, release, ordinary installs, root
  installation and publication gates remain separate. Prior WORK bytes are
  archived privately with SHA256 `194ff85a416b97a4426291e12c5b04fb11919226c5d04838a6e023f936511aca`; all unrelated TODOs and earlier
  CHANGELOG bytes are retained.

## 2026-11-14 — Content-aware guarded documentation test

- The reproducible-docs test uses an explicit patch with external/textconv diffs
  disabled, retaining the worktree/index boundary and disabled index refresh.
  New real-Git cases accept stat-only and staged/index-equal changes, reject
  unstaged bytes/deletion/mode changes, and verify raw-index preservation.
- The original cross-date oracle fails with identical output bytes; the repaired
  focused pair passes. Full documentation pytest passes 58 cases; core passes
  2,017 with 92 existing skips, derived passes 498 with seven existing skips,
  and Lessons passes 204 at 95.989% combined coverage without exclusions.
  Runtime IDs/skip messages are unchanged; complete 313-file strict-build hashes
  match committed output at the qualified release-source epoch.
- The changed test is Ruff-clean; Scripts retain the same 72 existing findings.
  No runtime, dependency, pin, installer, workflow or generated bytes changed.
  This records local source checks only: independent review, controller main/hook/
  CI delivery, installation, native and publication acceptance remain separate.

## 2026-11-13 — Issue 255 verified release qualification

- [fontlab-python-examples v1.2.6](https://github.com/fontlabcom/fontlab-python-examples/releases/tag/v1.2.6) is released at `ff5177105afc80eeb2a3e58ebfb03531da5cbbd0`. Reviewed main/tag delivery, applicable CI and actual downloads match the qualified artifacts.
- Authored native/App/Pens teaching and bounded Lessons successors use Fly; the final source re-audit closes the consumer migration.
- Core tests pass 2,013 with 96 inherited skips; derived tests pass 498 with 7 inherited skips; Lessons passes 204 and authored tests 55. All four complete changed-module gates and 57 documentation tests pass, with exact 313-file parity. Main/tag hooks, CI, the public guide and immutable outer example sources are qualified. Genuine Lessons wheel/sdist ordinary installs match all 166 installed files and pass real provider identity and contour geometry checks; actual downloads match reviewed artifacts.
- Ordinary external installation is qualified; installed FontLab/native acceptance remains unproved under D43. The three outer examples are published source only and are not included in Lessons wheel/sdist artifacts.

## 2026-11-13 — Isolate the real ProperDocs configuration test

- The complete docs pytest process collected MkDocs before ProperDocs installed
  its replacement aliases. Material's cached SearchPlugin then inherited the
  MkDocs BasePlugin rather than ProperDocs BasePlugin; the real configuration
  test failed while it passed alone. Installed-source inspection and isolated
  import-order probes reproduced the exact class-identity mismatch.
- Only that test now loads the real configuration in a fresh `-I` child, imports
  `properdocs.replacement` first and inserts the known project root explicitly.
  It retains `on_config(config) is config` and exact search language `['en']`;
  captured child failures fail the parent test. No plugin doubles, skips, runtime,
  configuration, dependency lock, browser asset or generated-output edits.
- In the separate hash-locked Python 3.13 docs environment with test-only
  pytest8.4.2: before, 1 failed/56 passed; after, focused 1 passed and the full
  docs suite 57 passed. Scoped specification and quality review pass; the
  controller strict docs build and full 57-test docs suite pass (51.55 seconds).
  The one pre-existing import-order lint finding remains;
  no new finding. No package installation, native or publication action.

## 2026-11-13 — Fly teaching imports (Issue 255 candidate)

- Authored Echopy examples and their current teaching fences access native APIs
  through `fly.fl`; extension instrumentation keeps `fontlab_echopy.extensions`
  and original registry keys. Overlay menu ownership uses canonical
  `fly.ap.qt.menus.OwnedMenus`. Supported outline lesson pens use `fly.pens`.
- Lessons and installer dependency records require genuine Fly>=1.3.0. The
  FontTools binary export extra and internal/compiler provider imports remain.
  Only the changed outline destination hash advances; original lesson source
  hashes, all 231 adaptation identities, 24 Scriptmix targets, frozen baseline
  files, licences and fixtures are preserved. Six explicit Lessons successors
  keep the existing original/current contract checks strict.
- arm64 CPython 3.11: core 2,013 passed/96 inherited skips, separate first-party
  Examples TypeRig-derived tests 498 passed/7 inherited skips, Lessons 204 passed
  at 95.99% controller aggregate coverage (the separate lane receipt was
  96.17%). Authored focused tests: 55 passed. Every complete
  changed production module exceeds 80% statements and branches with zero
  exclusions: Echopy examples 100%/100%, overlay 98.31%/91.67%, outline lesson
  94.59%/90%. Preservation and all Scriptmix destination checks: 42 passed.
- Genuine disposable candidate wheel/sdist
  `1.2.6.dev0+g341a66520.d20261113` match all 151 source/fixture/menu files;
  ordinary installed Fly1.3.0/App1.2.15/Pens1.0.5 identity, triangle measurement
  and dependency checks pass. This is an uncommitted-source candidate artifact,
  not a final release. Provider metadata has no reverse Fly/Lessons cycle.
- API path audit passes; changed example/test lint passes. The exact 72 existing
  Scripts lint findings and outline lesson's existing import-order finding are
  unchanged. Graph analysis reports four affected flows; its bounded flow
  omissions require corroboration with current source. No native, publication,
  release or integration acceptance is claimed. Independent source review and
  controller source/strict-module/docs gates pass; fresh-main/pre-push delivery,
  actual remote/CI verification and final released/native acceptance remain open.

## 2026-11-12 — Scriptmix absorptions after WP03/WP07 (Issue 250)

- `scriptmix-absorptions.json` records seven more Scriptmix scripts that WP03 (`1e620fbd`) and WP07 (`b52710a0`) retired after absorbing them into launcher tabs: Master Metrics Table, Exceptions Finder, Scale Advances, Round Advances, Tabular Width, Copy Metrics From Reference and Batch Rename. Each row carries its frozen source SHA-256, removal commit and the App module that declares the tab.
- `tests/test_issue122_E15.py` now verifies a removed duplicate destination through `check_destination` instead of requiring the file; `tests/test_scriptmix_destinations.py` pins 14 absorptions and their three removal commits. No pin was removed or weakened. This repairs the four `test_issue122_R1a/R1b/R1c/R3` failures (plus E15/E16) that main-vs-Scriptmix-main produced.

## 2026-11-12 — D46 documentation pass (Issue 250)

- Landed on `main` this session (Issue 250): `85dda66` (rows 24 and 30), `812bad0` + `beab3d6` (row 31), `bc05bbd` (Node Table history-follow TODO annotated with the consolidation-pin blocker), `8bc0c5a` + `a765886` (14 unresolved licence assets pinned absent; retirement licence fields name the upstream SPDX expression), `144c755` + `f6ccc57` (weekly schedule for pin-freshness) and `fe46908` (dispatched run 43255331095 recorded). No source changed in this pass.
- New open native check in TODO: Node Table on the "b" glyph window of an owned copy (owner; no `FL.fl` setters).
- New open TODO row: the Q5 licence audit (D46 licence rows).
- `WORK.md` now holds a short current status. Its previous 1,035-byte WP09 round note (SHA-256 `b9c4df67f464de73a483b1bb745e316f40d66569a3d1ee58bb1075b955819d62`) is archived on the workspace data volume; the facts it records (nine Labs, 48 compatibility launchers, 2,470 passed with 99 skipped) are in earlier CHANGELOG entries and the open TODO rows.

## 2026-11-12 — Pin-freshness runs weekly (Issue 250)

- `.github/workflows/pin-freshness.yml` gains `schedule: cron '17 5 * * 1'` (Mondays 05:17 UTC), so Scriptmix drift is caught without an Examples push or pull request.
- `tests/test_pin_freshness_workflow.py::test_workflow_when_read_then_runs_weekly_on_a_schedule` pins one weekly cron.
- Pushed as f6ccc57. A dispatched run on `main` passed (run 43255331095); the first scheduled run is still to be observed.

## 2026-11-12 — 14 unresolved licence assets pinned absent (Issue 250)

- Closes the TODO row "Resolve the 14 unresolved licence-provenance records from the 2026-10-15 closing check". The row, which 544659f had re-added, was stale. d3ab76d (2026-10-15) replaced all 14 assets with self-authored files. 9c53f92 (2026-10-20) then removed the whole `ports/` tree, `catalog/licenses.json` and the replacement generator, and that removal is archived outside the repository. None of the 14 assets is tracked on `main`.
- New `tests/test_unresolved_licence_assets_absent.py` pins each asset's original path, the SHA-256 of its upstream bytes and the SHA-256 with all whitespace removed. The values come from `d3ab76d^:catalog/licenses.json` and the blobs. A tracked file at an original path, with the same bytes, or with the same content once whitespace is removed fails the test until its licence is recorded or it is replaced. The empty `nostyle.qss` is checked by path only.

## 2026-11-12 — Retirement licence fields have one meaning (Issue 250)

- `menu-adaptations.json`: a retirement's `license` now always means the SPDX expression recorded for the retired file named in `source` (no code is shipped; not claimed to be the Qt/PyQt upstream's licence); an adaptation's `license` keeps describing the first-party rewrite. Nine free-text values were normalised without adding a claim: two `BSD-3-Clause headers; GPL-3.0-only collection metadata` became `BSD-3-Clause AND GPL-3.0-only` (as in five sibling records), and `Apache-2.0 (archived implementation)` / six `Apache-2.0 (no source redistributed)` became `Apache-2.0` (the six already carry `source_body_redistributed: false`). The rule is stated in `policy`.
- `tests/test_adaptation_records.py::test_retirement_license_when_read_then_is_spdx_for_the_retired_source_file` enforces it.
- Still open: the Apache-2.0 retirement records describe the first-party port, while NOTICE:158-160 records BSD headers plus GPL-3.0 collection metadata for the pyqt-official upstream; see the licence-provenance TODO.

## 2026-11-12 — Node Table history-follow row annotated (Issue 250)

- TODO row for the Node Table keeping stale coordinates after a native Undo now records why it is not fixed here: the script is a pinned proposed consolidation source (85dda66; changing it fails the consolidation, R1b and R3 disposition tests), so the fix moves to the App Node Editing Lab tab. No code change.

## 2026-11-11 — Scriptmix pin checks run in public CI (Issue 250)

- New `.github/workflows/pin-freshness.yml` (push to main, pull requests, manual) checks out public `fontlabcom/fontlab-python-scriptmix` main with full history and no persisted credentials, sets `FONTLAB_SCRIPTMIX_ROOT`, and runs `tests/test_scriptmix_pin_freshness.py` and `tests/test_scriptmix_destinations.py` with pytest under uv. Permissions are `contents: read`; it has no Pages, publishing or secret steps, and actions are pinned to the same SHAs as `docs.yml`.
- App is private, so CI sets `FONTLAB_EXAMPLES_SKIP_APP_TAB` to a stated reason. Only the App tab literal check skips, and only when the App module is absent; the absorption row, Scriptmix consolidation, launcher and removal-commit history checks still run first. With App absent and the variable unset the check fails, and a present App module is always checked. The workflow fails on any skip other than the App tab one.
- `stale_pins` now collects that skip per row and checks all 24 Scriptmix-hosted rows before skipping, so one absorbed row cannot hide a later stale pin.
- `tests/test_pin_freshness_workflow.py` pins the workflow's checkout, environment, skip filter, read-only permissions and full-SHA actions.
- Local CI simulation (fresh Scriptmix clone, no App): 26 passed, 1 skipped (App tab check for 7 absorbed rows). A drifted Scriptmix file fails with `stale pin`; unsetting the variable fails with `App does not declare tab`. Mutants: skipping the App check even when App is present, skipping without the variable, skipping before the Scriptmix checks, and letting the skip stop `stale_pins` each fail 1 test.
- TODO row reworded: the App tab literal check in CI stays open (local gate only).

## 2026-11-11 — Scriptmix absorbed destinations followed; frozen pins kept (Issue 250)

- Scriptmix cb3a9505 (WP05 re-land) removed seven `Scripts/Contours` scripts that Examples rows name: Align And Distribute, Correct Contour Direction, Make Compatible, Optimize Start Points, Remove Overlap, Round Coordinates and Transform. Each was absorbed into an implemented launcher tab. Eight Examples tests (E16, R1a, R1b, R1c, R3, menu consolidations, rescued menus, pin freshness) failed with missing files in the pre-push hook.
- No frozen hash, path or count changed. The new `scriptmix-absorptions.json` records each removed path with its last sha256 (equal to the Examples pin and to Scriptmix's consolidation `source.sha256`), `removed_by` cb3a9505, the launcher path and tab, and the App module that declares the tab.
- The new `tests/scriptmix_destinations.py` still hashes a present file strictly against its pin, including a listed path that reappears. An absent file passes only when all of these hold: its absorption row matches the pin; Scriptmix marks the same bytes absorbed and implemented into the same tab; the launcher exists and parses; App declares the tab as a string literal; and git shows the file at `removed_by^` with those bytes and absent at `removed_by`. Git is `/opt/homebrew/bin/git` when present, otherwise `git` on PATH; paths with no Examples pin skip, with a reason, when there is no git executable or Scriptmix is not a git checkout.
- Mutants: dropping a row fails 3 tests; one changed hash byte fails 4; a wrong `removed_by` fails 1; a consolidation set back to proposed fails 3; renaming the App tab literal fails 1; restoring the strict missing-file check brings back the original 8 failures.

## 2026-11-11 — Font Reference Image Viewers: App minimum decided as v1.2.4 (Issue 250)

- Decision: both viewers need App v1.2.4. App v1.2.0 is the first release tag with `qt.images.viewer.model.show` and `show_bounded`; in FontLab the bounded viewer's shortcuts also need 6ece10e (`QAction.setShortcut(gui.QKeySequence(shortcut))`, from a native PythonQt probe), first released in v1.2.4. App has not changed the viewer package since: `git diff v1.2.4 origin/main -- src/fontlabapp/qt/images/viewer/` is empty.
- The scripts keep stating `App>=0.2.156.dev0`. Both are proposed consolidation sources in `menu-consolidations.json` (absorbed into Image Viewer Lab), and Scriptmix `menu_layout.py` refuses a proposed source whose bytes changed; editing either docstring fails four `tests/test_menu_consolidations.py` tests. This follows the Stem Blend 1e-5 decision.
- `tests/test_image_viewer_app_floor.py` records `DECIDED_FLOOR = "1.2.4"` and checks it against the sibling App checkout's release tags (oldest tag defining both entry points and carrying the shortcut fix) and against the `[tool.fontlab-install]` floor `fontlab-fontlabapp>=1.2.0`. Mutants: `1.2.0` fails one test, `1.1.8` fails two.
- The TODO row stays open for the docstring update.

## 2026-11-11 — Standalone stem-script tolerance recorded as open (Issue 250)

The App Stem Blend and Scale With Stem Compensation writers now accept 1e-3 read-back drift. The standalone scripts keep 1e-5 because proposed consolidation sources must stay byte-identical (menu layout check); TODO records the false-refusal risk and the Stem Interpolation Lab absorption that resolves it.

## 2026-11-11 — Live Copy Layers From Font and Stem Blend layer proof (A2 report 17)

- Copy Layers From Font: six layers copied as one Undo row, source font untouched, saved/reopened equal; glyphs with hints or guides are refused with "hints or guides are not transferred", the intended refusal.
- Stem Blend creates an ordinary layer: isMasterLayer and autoLayer are False after Apply, Redo and reopen.

## 2026-11-11 — Node Table live check (A2 live report 14 (FontLab 9.0.9809))

Node Table on Examples main 7477f67 (fid 4909, glyph b, Regular, 32 nodes; `r14n_*.json`): every table X/Y equals native coordinates after open and after Refresh; editing row 0 X 304 to 309 and Apply gave one Undo row "Node Table" with native and table both 309; after Undo native reads 304 and the document is clean, and the table equals native again after Refresh. The panel closed cleanly.

## 2026-11-11 — Docs pipeline pins follow the WP09 labs pages (Issue 250)

The WP09 merge (bbfd241) added nine launcher menus and the `current/labs` section (nine pages plus index), so the Documentation workflow failed four pins: menu and page counts 100 to 109 (`test_pipeline_site.py`, `test_pipeline_history.py`), generated file count 303 to 313 (`test_pipeline_build.py`) and the search-location set (ten `current/labs/*` locations added). The commit also carries the regenerated `src_docs/md` source links (101 files, now pointing at f9d4d5f). Pins updated to the measured values from a local `src_docs/build.sh` build; 42 pipeline tests pass. No assertion was loosened.

## 2026-11-11 — R3 package fake exposes `fgPackage` (Issue 250)

App `dependency_values` now reads `package.fgPackage.glyphs` (App e4b69da). `HostPackage` in `tests/test_issue122_R3.py` gains that attribute with its glyphs in order, as the real `flPackage` has; 31 cross-font tests failed with `AttributeError` without it. No assertion changed.

## 2026-11-11 — Issue 250: Echopy signature-reading and owned-helper examples

- New `examples/echopy/signature_reading.py` (reads a signature, falls back to `(*args, **kwargs)` when `inspect.signature` raises `ValueError`, as it does for every native FontLab constructor) and `examples/echopy/owned_descriptors.py` (installs Echopy helpers only where the name is free and calls them through `get_extension` on immutable native classes), plus the guide `src_docs/md/echopy-native-examples.md`. Eight offline tests in `tests/test_echopy_native_examples.py` (the fallback case uses a class whose `__signature__` raises `ValueError`, so it holds on Python 3.11–3.14; review I-1) (examples at 94% line coverage; the misses are the two `__main__` guards). tests_docs inventories updated for the new page (302 to 303 built files, one more search location); `-p 'test_pipeline_*.py'` 42 tests OK; the other tests_docs and core-suite failures (3 errors, 10 failures) are identical without this change. Generated `docs/` was not regenerated here: the published output is built by the docs workflow.
- Live in FontLab 9 via `fl-native.sh --mutating --lane issue250-i3`: both examples ran. Signatures: flNode/flGlyph/flLayer/flPackage print the fallback with 118/129/186/229 public members. Owned helpers: `has_layer` and `layer_names` on `flGlyph` report `immutable`; the demo reached `layer_names` through `get_extension` and returned `[]` for a detached empty glyph. The first live run exposed a bug in the draft (native `flGlyph("name")` raises `TypeError: Incorrect argument type. flGlyph or flObject expected`); the example now calls `flGlyph()`. Ledger row 31 (no TODO line exists in this repository) has both halves proven.

## 2026-11-11 — Issue 250: live FontLab check of the Echopy native-identity examples

- Ran `fontlab-echopy/examples/native_smoke.py` inside the running FontLab 9 through `verification/issue-104/fl-native.sh --mutating --lane issue250-i3` (Remopy `execute_script`; no font opened or edited): identity, constructors, native argument conversion, native return type, properties and extensions all `true`; native-name coverage fontlab 110, fontgate 125, fontpr 58, PythonQt 12 plus 12 children. A second probe confirmed `echopy.fontlab.flGlyph/flLayer/flNode/flPackage` are the native classes (`is`), `flWorkspace.instance` stays a `staticmethod`, and `inspect.signature` on the native constructors raises `ValueError` (builtin wrappers), so signature reading relies on the shipped `.pyi`, not runtime introspection. Not covered: no authored Examples page with "signature-reading" or "owned descriptor" snippets exists in `src_docs/md`, and the rendered-guide half is unverified, so the ledger row stays open.

## 2026-11-11 — Issue 250 WP09: nine core PythonQt lab routes

- Added nine lazy Labs entrypoints and replaced 48 old menu bodies/routes with
  small compatibility launchers selecting their exact named profile. Retained
  the three original Models/Forms Lessons entrypoints byte-for-byte. The
  transitional active count is 109; final menu removal remains WP11 work.
- Kept all 100 source commit/hash identities and original adaptation/rescue
  records unchanged. Recorded 51 implemented lab destinations and 48 current
  compatibility hashes separately; behavior parity and native acceptance remain
  false. Source data recovery uses the existing reviewed Scriptmix resolver.
- Focused arm64 Python 3.11 launcher and ledger checks: **63 passed, zero failed**.
  All 57 changed/new launcher modules have **100% line and branch coverage**;
  pinned Ruff 0.14.10 passes these launchers and the two focused test modules.
- Prepared full suite equivalents pass **2,470 tests with 99 existing skips**
  (core: 1,972 passed/92 skipped; separate R process: 498 passed/7 skipped).
  Existing behavior oracles exercise the migrated live App implementations;
  immutable byte checks use the reviewed historical resolver. Canonical-wrapper
  and native acceptance remain separate.
- Restored generated source pages to their committed historical bytes after
  catalogue tests; no dirty/new launcher is assigned a fabricated immutable
  source link. WP11 must regenerate current pages after reviewed commits.
- Updated the transitional menu counts and runtime prerequisites. E01/E03
  explicitly require fontlab-python-lessons; all new routes require the matching
  App WP09 candidate, not merely the original profiles’ older App minimums.

## 2026-11-11 — Issue 250 WPF: WP01 integration on current main

- Resolved the CHANGELOG conflict without dropping current-main or WP01 entries;
  retained all 100 source identities, 25 proposed lab destinations, immutable
  manifests and current launchers. Independent source review verified every
  recorded commit/blob/hash and the complete tracked inventory.
- Final arm64 Python 3.11 prepared full-suite equivalent: **2,412 passed,
  99 existing skips, zero failures** (core 1,914/92; separate R process 498/7).
  The R process used a genuine wheel built from the final sibling App source,
  version `1.2.10.dev33+g277a0016a.d20261111`, installed into a lane-local target.
  No production module changed; per-module coverage is not applicable.
- Exact `repos.sh` provisioning was blocked by PyPI DNS. After copying cached
  Ruff 0.14.10 into the lane-local cache, offline `uvx ruff check` passed the
  changed test file. The prepared
  runs preserve both test selections and the controller coverage arguments;
  they do not establish a canonical-wrapper or native FontLab pass. One initial
  prepared R run had five installation-path assertion failures, corrected by
  installing the same wheel under `site-packages`; no oracle was changed.

## 2026-11-11 — E6 fake Widget gains isWindow/updatesEnabled (Issue 250)

- App `_enable_floating_updates` (63f936f) calls `isWindow()`/`updatesEnabled`; the native-faithful fake `Widget` in `tests/test_issue122_E6.py` now provides them, fixing two dock tests that failed against App main 03ff266.

## 2026-11-11 — pin freshness: explicit root must exist (Issue 250)

- `FONTLAB_SCRIPTMIX_ROOT` set to a missing directory now fails instead of skipping; skip only when the variable is unset and no sibling checkout exists. Two tests added. CI still runs only tests_docs; wiring is an open TODO.

## 2026-11-11 — Scriptmix destination-pin freshness check (Issue 250)

- `tests/test_scriptmix_pin_freshness.py` hashes every Scriptmix-hosted row of `menu-adaptations.json` (24) against the sibling checkout (`FONTLAB_SCRIPTMIX_ROOT` or `../fontlab-python-scriptmix`) and reports each missing or stale pin by name; a synthetic test proves the helper flags changed and missing files. It skips without a checkout. Existing `test_rescued_menus.py` only checked that the files exist.
- Verified against origin/main Scriptmix: all 24 pins current. Core suite 1893 passed, 96 skipped, 10 failed; the same 10 `test_issue122_E12.py` failures occur on origin/main (1891 passed) because the Echopy Qt-stub workspace is not provisioned here. Ruff clean on the new file.

## 2026-11-11 — Issue 242 WP01: proposed consolidation ledger

- Added 100 exact committed source identities mapped to 25 proposed lab paths,
  with exact tab captions, distinct source actions, existing test routes and dated
  pending acceptance. All 100 current launchers remain; no original manifests,
  source hashes or Lessons provenance records changed.
- Reused Scriptmix's compatibility-aware ledger/source resolver. Five new tests
  cover all source bytes, 494 historical rescue identities, 24 cross-repository
  adaptation pins and the sixteen packaged Lessons menus. Retirement, behavior
  parity and native acceptance remain separate concepts.
- Focused arm64 Python 3.11 checks: 33 passed (five new and 28 unchanged
  adaptation/curated tests); changed Python file passes Ruff. The initial new
  tests failed before the resolver existed. No Examples production module changed,
  so per-module runtime coverage is not applicable here; shared resolver coverage
  is recorded by Scriptmix.
- Full lane-contained G-Examples suite equivalent: 2,408 passed, 99 existing
  archive opt-in skips, zero failures (core 1,910 passed/92 skipped; separate R
  process 498 passed/7 skipped). It preserves the controller recipe's pytest
  arguments and uses a genuine matched App wheel for the R process. The canonical
  quality wrapper remains unexecuted because its output paths leave this lane;
  the lane report retains the exact command and evidence. No native acceptance
  is claimed.

## 2026-11-10 — Issue 250: Node Table, collections and viewer tests

- Node Table: tests prove a failed selection-property write restores the row's opening `selected` and `__smart_selected` flags while other rows still sync, and that a refused (auto-layer) edit leaves canvas selection unchanged.
- Collections page: the entry-count assertion now normalises whitespace; the page states that an entry is one `Scripts/<category>/<name>.py` file, and the test checks that wording.
- Font Reference Image Viewers: tests require both scripts to state exactly one, identical App floor. The floor value itself is unverified (see TODO).

## 2026-11-10 — live font editing rule (Issue 250, D44)

- AGENTS.md: agents test and edit the font open in FontLab 9, starting from the Desktop VFJs, and may save them.

## 2026-11-10 — install.vfpy always reinstalls scripts and dependencies

- Every install copies all files from `Scripts/` afresh and replaces any file
  already at the same path. A symlinked script folder is replaced by a real
  folder; the link target is never written. A directory where a script file
  belongs is still refused.
- Required packages are installed on every run. Packages that no package
  index carries (the fontlab-\* packages, pythonqtside) are installed from
  checkouts beside this one through their own `install.vfpy`, once per run
  and safe against cycles. uv receives every other requirement, so version
  ranges, markers and extras are enforced. Without uv, sibling checkouts are
  still installed and only the remaining missing requirements are reported.
- The installer is byte-identical across all eleven installer repositories.

## 2026-11-07 — public site review corrections

Both catalogue workflow jobs now fetch full history where catalogue generation needs the last Scripts commit. Genuine depth-one/depth-two checkouts with docs-only children reproduce the previous error and recover all immutable catalogue links after fetching history. The explicit English build validates all 44 historical vendor hashes and references before omitting exactly 35 unused language helpers. The remaining nine vendor assets retain their original bytes. The current component manifest binds primary package notices, embedded preferred sources and CSS/icon provenance; all 36 notice files from 31 locked Python distributions remain. Historical incomplete inventory records remain historical.

The revised pipeline passes 41 tests. Eleven focused English-hook tests cover the whole new module at 100% combined coverage without exclusions. Fresh isolated Chrome 153 desktop/mobile ordinary-word searches navigate real results using the bundled English worker with no omitted-helper request. Runtime/Script bodies and destination pins remain unchanged; previous runtime evidence is reused, not presented as a new runtime run. Independent review and actual source/output/CI/live qualification remain pending.

The 13 Lessons failures are inherited by exact BASE-identical root/package file pairs; no separate BASE pytest cohort was recorded.

## 2026-11-07 — public catalogue site candidate

Implemented the full authored site on the exact documentation hash lock, light fltheme26, metadata/hash/immutable-source catalogues and the two-job immutable output publisher. Retained legal/source history and moved authored output-folder guides to `source_guides/` where applicable. Git attributes preserve exact legal/output bytes through index, checkout and archive, including CRLF payloads. All 26 pipeline tests pass per site, including actual local Git publisher boundaries, epoch/parity, links, content and privacy. Independent exact-lock rebuilds match every generated byte and mode. Fresh isolated Chrome 153 desktop/mobile ordinary-word search, result navigation, Escape and mobile drawer checks pass. Outside-click focus on BODY remains a known limit.

Examples: 1891 core and 496 R tests pass; 99 existing archive opt-ins skip. Lessons: 186 pass and 13 inherited root/package menu-description parity assertions fail; all runtime and Script bytes remain unchanged.

The scoped licence inventory does not close historical embedded-dependency/source-availability findings. Source/main/output/Pages/live qualification and independent approval are still required; this entry does not claim publication or native acceptance.

## 2026-11-05 — independently approved documentation applied

[Task 2 final review](../verification/issue-230/task-2-fix2-review.md) records
SPEC PASS / QUALITY APPROVED. The [78-file application receipt](../verification/issue-230/task-2-apply.json)
includes this repository's six guides and preserves all 21 repository heads,
branches, indexes and non-selected diffs. This is applied documentation evidence,
not a new product test, installed artifact, native result or publication.

[Round 2 independent review](../verification/issue-230/round-2/repair-review.md),
[application](../verification/issue-230/round-2/apply.json) and
[controller verification](../verification/issue-230/round-2/controller-verification.json)
include this repository's `TODO.md`. The complete round
has 26 successors across the workspace; its acceptance is source/documentation-
receipt scope, not runtime/native acceptance.

The complete earlier handoff/history below retains its proposal-stage statements
and dated source pins. Later review, application and delivery status belong in the
[live workspace ledger](../verification/issue-230/progress.md). Original future,
native, artifact and preservation contracts remain binding.

## 2026-11-05 — documentation reconciliation proposal

Prepared repository-specific organization, test and MVP/delivery guidance from current source/test configuration and retained Issue 207–211 evidence. Distinguished current canonical layout from qualified candidates, future plugin ownership and unfinished native/artifact gates. Preserved all prior work and changelog evidence; no runtime completion, installation or publication is claimed. Historical checked tasks now require receipt/current-scope reconciliation rather than being silently counted complete.

## 2026-11-05 — planning chronology reconciliation

Dock-refusal and priority source receipts are historical source acceptance, not native completion. Preserve all27constructor/parent-death,28show routes and four-font/history tests. Existing production route-A zone writer replaces the obsolete request to create another public writer; native/serializer boundaries stay open. Historical passing results retain their dated source and acceptance scope in the entries above and original history below. This documentation change creates no new runtime acceptance.

______________________________________________________________________

## this_file: CHANGELOG.md

## 2026-11-03 — v1.2.1: Qt Slot Reference no longer blocks quitting FontLab

- The panel watched the widget focused when it opened. When that widget was
  destroyed (for example, by closing its font), the panel could no longer
  disconnect from it, so it refused every close, including FontLab's Quit.
  Each watched widget now has its own signal scope, which is released when the
  widget is destroyed. A regression test covers this.
  Pinned SHA-256 values are updated.

## 2026-11-03 — Issue 205 package API paths

- Migrate menus, Lessons and documentation to App's canonical domain modules;
  add the deterministic stdlib `tools/migrate_app_paths.py` with explicit
  Fontport and Remopy renames and boundary/idempotence regression tests.
- Follow the new module layout in import doubles, source-file checks, identity
  assertions and API metadata while retaining all existing assertions.
- Refresh current destination, regression-snapshot and documentation hash pins,
  including refactored sibling Scriptmix destinations. Preserve archival hashes.

<!-- workspace-handoff:2026-11-03 -->

## 2026-11-03 — fixes from runs inside FontLab 9

- GetGo tools read their fixture manifest and licences as UTF-8; FontLab's Python
  defaults to ASCII and failed with UnicodeDecodeError. Pinned SHA-256 values updated.

## 2026-11-03 — installer options, licence and cleanup

- Added `install.vfpy`: copies `Scripts/` into FontLab's Scripts folder (merging with
  other extensions) and links the `fontlab_python_lessons` package; verified inside FontLab 9.
- Removed the stray tracked symlink `Scripts/Contours/Contours`.

## 2026-11-03 — documentation handoff for November 2–3

Accepted feature aa27c4a fixes Unicode dock refusal. Local ABchanges27 direct panel lifetimes and12 nonreserved inherited terminal controls.

Focused checks pass, with two refusal-reporting review fixes; full current coverage/catalogue/artifact/native gates remain pending.

Observed canonical checkout: `main` at `8648fd4528e1`. No source integration is performed by this update.

Updated the requested AGENTS/TODO/PLAN/CHANGELOG/README documentation and
recorded the paused state. Existing project text, examples and history remain;
no runtime source, installation, native session, branch/ref, release or site was
changed by this documentation maintenance. Source/archive/ordinary/native and
promotion acceptance remain separate claims. Detailed workspace evidence is
recorded in the root CHANGELOG and retained verification reports.

<!-- /workspace-handoff -->

## PythonQt examples (issue 201) — 2026-11-03

Added six short, commented PythonQt scripts in `examples/pythonqt/` (live glyph
panel, glyph table model, canvas overlay with a shortcut menu action, signals
and timers, saved settings, batch with progress) and offline checks in
`tests/test_pythonqt_examples.py` (compile, import without FontLab, pure logic).
They sit outside `Scripts/`, so the 100-menu catalogue, hashes and docs are
unchanged. The inventory found no stale `fontport.ui`, `fontlabapp.actions` or
Echopy Glyphs/vanilla references here; every `fly.ap` module used still exists.

Native results (FontLab 9, owned copy): after f8cb86d all six examples passed.
The overlay painter drew, its menu action was added and removed (Tools menu action
count 0, then 2, then 0). Before that, the panel, table and batch examples failed on
a non-existent fgLayer.advanceWidth and now read fgGlyph.width; the test fakes mirror
the real fgLayer. The overlay example keeps its install state in sys so a later run
can remove it. Not claimed: behaviour beyond what was observed in those runs.

## Unicode dock refusal and recovery — 2026-11-03

Retain refused Close for retry or parent-destruction cleanup, preserving controls.
Five new checks and accurate Qt doubles pass normal 1842 core/496 TypeRig and both
installed 1846 core/496 TypeRig; changed script 94.42% combined. Existing skips and
native acceptance remain explicit. Update only the current script-source link;
all historical hashes and remaining 27 constructor/native/history scope remain.

## Unreleased — owned priority messages

Four warning routes preserve modal results and use an owned priority helper; SVG
warnings now use the FontLab main window as parent. Proof Text Coverage keeps its
input dialog above the tool on every show. Source gate2333passed/103skipped; all31
changed modules above80%. Qt5/Qt6 warning integration8passed each. Native and
matching installed-artifact acceptance remain pending.

# Changelog

## 2026-11-10 — Issue 250 documentation round

- AGENTS.md describes the delegation, integration and release workflow.
- WORK.md reset to the current round; the earlier bytes are archived on the owner's workspace data volume, not public.

## 2026-11-01 — Independent panel priority (source candidate)

- Add `WindowStaysOnTopHint` to the existing Tool flags of27 independent modeless panels. Retain parent, type, controls, signal ownership and Close behavior; the Unicode Issues Dock and child widgets are unchanged.
- Refresh all63 affected adaptation destination pins and27 generated menu-page hashes. Historical source pins and licensing remain unchanged.
- Exercise priority plus cleanup through actual menu show functions; update two nested-coordinate assertion sites for current pytest with strict point-count/order checks and the original approximation tolerance. Native acceptance is pending.

## 2026-10-22 - Follow App and Scriptmix master-metrics changes

- `menu-adaptations.json` pins Scriptmix Font Info/Master Metrics Table at its new bytes (08244e0e…), which write through App `master_metrics`.
- `test_issue122_E6` expects no `UpdateAll()` after a selection: App `select_glyphs` dropped it because it queued glyph ids (fl#8537).

## 2026-10-22 - Coverage tests for three scripts

- `tests/test_cov_*.py` cover Font Drop Inspector, Glyph Snapshot Console and Symbol Tag Search (99-100% branch coverage). Script bytes and pins are unchanged.
- The workspace coverage gate runs this suite with `COVERAGE_CORE=pytrace`: coverage's C tracer re-installs itself when the console chains `sys.gettrace()` and so dropped the console deadline.

## 2026-10-22 - Complete queued-update disclosure

- Disclose queued ids and date caveats in contour, drawing and metadata tools.
- Strengthen visible-message regressions and refresh generated pages and pins.

## 2026-10-22 - Pending native update disclosure

- Carry pending-update disclosure through layer-copy, scale and Unicode results.
- Refresh local and Scriptmix destination pins and queue-preservation tests.

## 2026-10-22 - Destination pins and documentation cleanup

- Updated 17 Scriptmix destination-pin occurrences to sibling script bytes and
  54 examples destination-pin occurrences after docstring whitespace cleanup.
- Removed unused NOTICE-prefix metadata, refreshed the complete NOTICE hash,
  fixed notice spacing and replaced remaining README review terminology.
- Regenerated menu pages. Core, TypeRig, documentation tests and site build pass;
  source-side pins, licence credits and script behaviour are unchanged.

## 2026-10-22 - Public wording

- Replaced internal review terminology with plain installation, dependency and
  source-credit wording. Removed generic qualification status from menu help
  and guides; retained the mark-propagation behaviour note.
- Regenerated current menu documentation and retained third-party licence texts,
  copyright credits and historical source identifiers.
- Refreshed 357 destination-pin occurrences for edited menu documentation and
  aligned expected licence text snapshots. Historical source hashes and pins
  for unedited menus remain unchanged. All four offline gates pass.

## 2026-10-22 - Current-font tools and archived-source checks

- The collection now contains 100 practical menus. New panels cover models,
  dialogs, drag and drop, text, graphics, widgets, drawing, font naming,
  scripting queries, kerning recipes and TypeRig-inspired layer/node work.
  Shared host and UI behavior uses App through Fly.
- Historical menu records now contain 222 adaptations and 259 retirements,
  leaving thirteen packaged GetGo workflows pending acceptance. Another 42
  source-only TypeRig files have nine adaptations and 33 retirements.
  These source checks do not establish native compatibility.
- Default tests verify historical path/hash records without a `rescued/`
  folder. Optional archive audits fail on missing or mismatched files once
  the archive root exists, collect all full-archive failures and restore
  parse checks for retired thread/SQL sources. Historical bodies are not run.
- Public source and notice wording identifies the external archive. Reference
  API checks use `FONTLAB_REFERENCE_ROOT`, separate from the archive root.
  Scriptmix destination pins follow the reviewed Scriptmix files.
- Verified on Python 3.11 arm64: core menu tests 1,747 passed, 92 opt-in skips;
  TypeRig-derived tests 496 passed, seven opt-in skips; Lessons 199 passed,
  96.18% branch-inclusive coverage. `ruff check --no-cache Scripts` passed.
- Documentation tests on the prepared Python 3.12 arm64 environment: eleven
  passed with Homebrew Git on PATH. Native acceptance, clean final package
  delivery and site publication remain open.

## 2026-10-22 - TypeRig-inspired tools and the rest of the rescued backlog

- Tools: Kerning Copy Rules expands current-master copy rules such as
  `A|V A|W = T|o @ -5` into a pair list and copies it for Import Kerning
  Pair List. It never changes the font.
- Drawing: Stem Blend blends two layers of the current glyph with stem
  compensation on each axis into a new active layer named like
  `Stem 75x60 (Light)`, recorded as one Undo step. Names with @, # or
  `|temp|`, master names and existing layer names are refused.
- Tools: Symbol Tag Search, Pair Proof Generator and Layer Metric
  Comparison search names and native tags, build pair proofs and compare
  selected-layer measurements. None of them changes the font.
- Contours (new category): Node Table edits X and Y of all own nodes of the
  current layer with two-way selection sync. Node Slope And Handles sets
  node slopes and cubic handle lengths as proportions or Hobby tensions.
  Each Apply that changes coordinates is recorded as one Undo step.
- Tools: Copy Layers From Font copies mapped layers from another open font
  into the selected glyphs and never writes to the source font. Apply
  Unicode Map adds Unicode values from a pasted JSON name map. Drawing:
  Scale With Stem Compensation makes new scaled layers on checked masters
  with per-master stem targets. Each write is one Undo step.
- Other TypeRig panels, toolbars and tools map to existing Scriptmix tools
  or native FontLab commands; TypeRig library, launcher and `.trglyph`
  exchange code is retired. Ninety rescued third-party references
  (robotics, virtual worlds, medical simulation, audio editors, build
  utilities, generic widgets) are retired with their reasons.
- `menu-adaptations.json`: a retirement whose job a FontLab command does
  keeps disposition `retired`, and its reason starts with
  "duplicate-of native" and names the command. The App floor moved out of
  the records into each script's Setup line. Records for rescued files that
  never had a menu identity have no `source_menu` key.
  `tests/test_adaptation_records.py` pins these rules.
- Destination hashes recomputed from committed files, including the Scriptmix
  targets of the `round_coordinates` and `layer_backup` recipe rows and the
  TypeRig Layer panel row.
- The TypeRig tool tests now run in their own Python 3.11 process with the
  installed App and Fly; README gives both test commands.
- Active menus 90 -> 100; menu-identity adaptations 202 -> 222; retirements
  153 -> 259; backlog 139 -> 13; 42 more source-only records (9 adaptations,
  33 retirements). NOTICE gains the TypeRig and third-party reference
  sections; generated pages under `src_docs/md/current/` cover the 10 new
  tools.

## 2026-10-22 - Path Problem Report and Import Kerning Pair List

- Tools: Path Problem Report scans the current master in small, cancellable
  steps and lists open contours, closed contours with fewer than three
  on-curve nodes, repeated nodes and small node extents. It selects the
  glyphs with findings and exports the complete checklist as JSON. It does
  not change the font.
- Tools: Import Kerning Pair List previews pasted `left right value` lines,
  validates glyph and existing @class names, rounds values to whole units
  and applies the list to the current master as one kerning batch and one
  Undo step, with read-back. Any invalid row blocks the batch.
- Eight other recipe identities map to existing Scriptmix tools: Remove
  Overlap, Place From Bounds, Tabular Width (two), Copy Metrics From
  Reference, Round Coordinates, Correct Contour Direction and Duplicate
  Current Layer. Each row states its scope and any behaviour difference.
- Active menus 88 -> 90; adaptations 191 -> 202; retirements 153;
  backlog 150 -> 139. NOTICE gains the Recipe tools section; generated
  pages under `src_docs/md/current/` cover the 2 new tools.

## 2026-10-21 - Designer, font naming and scripting tools; thread, network and media retirements

- Designer (new category): Em Star Polygon previews a star or regular polygon
  in font units and draws it into the current layer as one closed contour,
  recorded as one Undo step. Coordinates are rounded to whole units; the
  contour is centred on half the advance and half the associated master's cap
  height. SVG output is secondary. The Qt Designer and pyuic form lessons map
  to Glyph Metrics Form. Replaces 15 identities and retires 12 (clock,
  bubbles, counter, OpenGL, plugin, rich-text and console demos).
- Tools: three font naming tools for the current master. Font Name Encoding
  Audit checks 14 naming and credit fields against ASCII, cp1252 and Mac
  Roman and requires ASCII PostScript names. Localized Font Names exports
  escaped name IDs 16 and 17 for AFDKO makeotf or fontmake feature files.
  Font Info Snapshot exports, reloads and compares JSON snapshots and refuses
  comparisons across masters. Replaces 7 identities.
- Tools: three scripting aids. Glyph Snapshot Console runs trusted Python
  queries on detached glyph records under a time limit. Saved Proof Sample
  keeps one proof string and reports its Unicode coverage in the current
  font. FontLab Qt Slot Reference lists widget signals and slots with
  practical PythonQt rules. Replaces 16 identities (one maps to scriptmix
  Metrics/Scale Advances) and retires 2.
- Retired without a new menu: 10 thread and SQL identities (fractal and
  synthetic transfer demos; the SQL sources report QtSql as unavailable) and
  72 network, IPC, declarative, media, web and launcher identities (no font
  action, or the Qt module is not exported by PythonQt).
- Active menus 81 -> 88; adaptations 153 -> 191; retirements 57 -> 153;
  backlog 284 -> 150. NOTICE gains one provenance section per batch;
  generated pages under `src_docs/md/current/` cover the 7 new tools.

## 2026-10-21 - Models, Widgets, Graphics, Drawing and Windows tools

- Models: seven tools (encoding chart, mark colours, review form, coverage
  grid, XML inventory, proof worksheet, review priorities). Mark Colours and
  Review Form save native glyph metadata; each Apply is recorded as one Undo
  step. Unsupported notes stay visible as named read-only rows. Review
  Priorities paints clickable stars and imports or exports bounded JSON queues.
  Replaces 26 earlier identities and retires both storageview identities.
- Widgets: five tools (font units calculator, proof groups, icon browser,
  palette roles, sketch pad). Palette Roles reads the panel's own palette,
  continues past missing named roles and gives role-based usage code. Sketch
  Pad follows the live Base and Text colours. Replaces 18 identities and
  retires 21 (clocks, games, animations, tutorials and the line-edit name check).
- Graphics (new category): five tools (proof layout, variant feature graph,
  review cards, proof pad, mark colour board). The board sets glyph marks by
  drag and drop; each changed drop is recorded as one Undo step. Replaces 10
  identities and retires both colliding-mice identities.
- Drawing (new category): Glyph Outline SVG exports the current-master outline
  with a font-unit frame; Glyph SVG Reference compares a static SVG with the
  current glyph. basicdrawing and transformations fold into Glyph Outline SVG.
  Replaces 8 identities and retires 23 (animation, effects, OpenGL).
- Windows (new category): Unicode Issues Dock and Glyph Snapshot Diff.
  Replaces 18 identities and retires 6 (screenshot, systray, recentfiles).
- Active menus 60 -> 81; adaptations 73 -> 153; retirements 3 -> 57; backlog
  418 -> 284. NOTICE gains one provenance section per category; generated pages
  under `src_docs/md/current/` cover the 21 new tools.

## 2026-10-21 - Public App helpers and plain wording

- The ten Dialogs and Text tools that read the glyph catalogue now import the
  public `fly.ap.glyph_catalog.capture` instead of a private App module. Same
  arguments, same result.
- Script docstrings no longer carry process wording ("reviewed App", "pending
  D25", "owner grant"). Archived replacements are described as Apache-2.0 own
  earlier work, as in NOTICE. 36 scripts changed; their hashes in
  `menu-adaptations.json` and the prior-baseline fixtures were recomputed.
  Behaviour is unchanged.
- `src_docs/md/collections.md` states the real counts: 60 menus, 73 adaptations,
  3 retirements, 418 backlog. A new test keeps the page in step with the data.
- Generated pages under `src_docs/md/current/` were rebuilt with `./build.sh`.

## 2026-10-21 - Dialogs, Drag And Drop and Text tools

- Dialogs: six modeless tools (scaffold wizard, batch recipe settings, expandable
  glyph search, proof text coverage, glyph inventory tabs, proof batch wizard).
  Batch recipes from the settings tool feed the proof wizard. Replaces 12
  archived identities; reuses App's fenced glyph capture.
- Drag And Drop: six modeless panels (deferred glyph report drag, font file drop
  shelf with workspace-confirmed opening, draggable glyph names, font drop
  inspector, proof word magnets, glyph pair board). Replaces 12 archived
  identities.
- Text: five drafting tools (calendar proof builder with Unicode digit coverage,
  font handoff letter, feature code draft, font review notes, script snippet
  notebook). Replaces 22 archived identities and retires 3 with a recorded
  reason (both XML schema variants; textobject, whose interface FontLab's
  PythonQt lacks).
- Active menus 43 -> 60; adaptations 27 -> 73; new `retirements` array in
  `menu-adaptations.json`; 418 identities remain backlog. NOTICE gains
  plain-language provenance for all 46 replaced and 3 retired identities.
- Native FontLab acceptance remains pending for all seventeen tools.

## v1.0.2 (2026-10-16)

Samples: 106 FontLab 9 GUI scripts under examples/samples (copied from Scripts/Samples with tools/sync_samples.py) and a Samples page in docs-export.

## 2026-10-16 - Samples GUI scripts

- examples/samples/: the 106 Samples GUI scripts copied byte for byte from FontLab 9's deployed Scripts/Samples (fontlab-samples 38cf218), with a README generated from each script's #FLM line and docstring (tools/sync_samples.py, --check). docs-export gains samples.md, an index link and a samples count. tests/test_samples.py; suite 1886 passed with fontTools; docs-export 43 files current.

## Release - GetGo testdata re-sync (issue 106)

Seven GetGo VFJs re-synced with getgo-fonts cf1319f (export fixes); manifest axes, name and hashes updated. Native: corpus 99/99, examples 13/13. Merged issue-101-pythonqt-examples into main.

## 2026-10-16 - GetGo examples native acceptance (moved from TODO.md)

- Owned GetGo copies close via close_font(save=False) (f151195); native status recorded in README and native_manifest.json (7ed3e39). Native run examples4-all: 13/13 pass, spacing 0.11 s, 0 stray documents (verification/issue-106/evidence/getgo/examples4-all). Suite 1881 passed with fontTools; docs-export 42 files current.

## 2026-10-16 - GetGo fixtures and provenance (moved from TODO.md)

- Copied the 99 GetGo VFJs unchanged into testdata/getgo (81 Apache-2.0, 11 CC0-1.0, 7 OFL-1.1) with the three licence texts and a manifest pinning source revision 25a4d6d7, SHA-256, glyph/master/axis counts, public code.fontlab.com page and VFJ/TTF links. Verified against the upstream checkout and fonts.json, all 297 links HTTP 200; `*.vfj -diff` in .gitattributes (ac98f06; tools/verify_getgo_source.py, 206 tests).

## 2026-10-15 — completed checklist (moved from TODO.md)

- Acquire, pin and Git-blob-verify all 805 pyqt/examples source files.
- Acquire, pin and Git-blob-verify all 764 eyllanesc/QtExamples source files.
- Catalog all 1,569 original files/resources with exact hashes and portable planned paths.
- Extract source imports, entrypoint evidence, resource associations and license evidence.
- Correct deferred-body launch/main-guard evidence and portable output filesystem errors; reproduce all mappings.
- Publish a categorized candidate index and retain every original mapping.
- Port every numbered example to PythonQt in FontLab: each is implemented or precisely blocked (06 QML, 08 packaging, 15 QtSql blocked; 11 removed by D4); implemented ones launch and close natively (workspace evidence examples-first-native-sdd/, tg4-second-batch/, examples-numbered-complete-scope.json).
- Port every official demo to PythonQt in FontLab: all 187 official entrypoints accounted (127 implemented, 60 precisely blocked); launch/inspect/close 137/137 and blocked records refuse launch (workspace evidence examples-interactions/, examples-batch9/).
- Port every official and additional eyllanesc/QtExamples entry to PythonQt in FontLab: all accounted (implemented or precisely blocked; 299 records, 148 implemented, 151 blocked); the 10 eyllanesc implementations pass natively (6ef7756).
- Provide simple in-host/external launch and owned cleanup. (2026-10-15 native: launch/inspect/close 137/137 implemented ports; all 151 blocked records refuse launch with NotImplementedError before host access; evidence in parent verification/issue-101-ecosystem/evidence/examples-interactions/ and examples-batch9/native-blocked-all.json.)
- Implement first four exact numbered-source ports and copy verified Designer UI.
- Record five individual source/resource MIT reviews in a separate port manifest.
- Provide first-batch named launch/inspect/close, retained handles and Remopy example.
- Accept first four source-loaded ports with native clicks, layout/text, alert dismissal/repeat, Designer OK/Cancel and tracked owned teardown.

## 2026-10-15 — issue 101/104 examples work completed (moved from PLAN.md/TODO.md)

- 148 implemented native-acceptance records carry exact evidence file/record
  citations with cross-checking tests.
- 14 Python and 3 QML candidates and all 69 shared-file ownership records resolved,
  preserving original identities and reasoning (`catalog/reviews.json`).
- Per-file licences and attribution for all non-pyqt-official ports, resources and
  original insights in `catalog/licenses.json` (14 resources still await an owner
  decision; see PLAN.md).
- D7: 187 official records relocated, 431 archive-verified files removed, prose-only
  public handoff copied from private commit 040b2e8; catalogue states/INDEX
  regenerated; source-dependent tests gated on `clean_room_pending` only.
- All 187 official examples independently implemented or explicitly blocked under
  Apache-2.0 (127 implemented, 60 blocked), with hash-bound receipts merged.
- Short-phase Remopy native acceptance driver and offline tests; native acceptance
  of the 187 clean-room records recorded with `tools/record_native.py`, re-run and
  re-recorded at f358589 after review R-examples (127 passed, 60 blocked verified).
- Native interactions: 106 passed and 21 skipped by reason; mouse/key/drop checks for
  22 ports: 20 passed and 2 skipped by reason.
- Nine native-checked recipes in `examples/recipes`, all passing through the
  Scripts-menu route (9/9). The two Glyphs scripts also ran inside Glyphs 3.5.1 and
  4.2 on an in-memory font (curve extent, shift, anchor move, other master untouched,
  components refused, empty list, path report); workspace evidence
  `examples-recipes/glyphs-app/`.
- Coverage review: 299 records, 148 implemented (each with native pass, evidence and
  file), 151 blocked (each with `blocked_reason`), 18 insights, 9 recipes.

## v1.0.1 (2026-10-16)

GetGo edit/export driver exports all variable fonts it can (rafi-italic-var Variable PS remains fontlab/fl#8507); tests find the workspace from any worktree; GetGo testdata re-synced.

- 2026-10-15: Docs integration complete. The docs lane wired `docs-export/` into
  fontlab-python-docs (its commits c8f6092 and 6a68778; nav entry "Examples"). Its
  source lock (ff4c5e4) pins this repository's export at be2712b: all 41 export files
  match their locked hashes, and the build has 40 example pages.

- 2026-10-15 (review R-L6e): replacement assets are recorded and checked only as exact
  generator output; the background is a deterministic PNG (no sips JPEG); the docs
  export manifest hashes the recipe READMEs too.

- 2026-10-15 (L6e): The 14 resources without an individual grant are replaced by
  self-authored files generated by `tools/replacement_assets.py` (editor icon,
  bullet-hole pixmap, synthesized shot sound, spin box images, background picture,
  four style sheets and a new style-switcher form); catalog/licenses.json has 0
  unresolved records, and the upstream identities and findings are kept. The 4 ports
  that load them passed native acceptance again (`tools/native_cleanroom.py`, now also
  for ports with replaced resources, recorded at d3ab76d) and their interaction checks
  (workspace evidence `examples-resources/`).

- 2026-10-15 (L6e): `tools/docs_export.py` exports the catalogue as Markdown pages
  with a manifest into `docs-export/` for the documentation site.

- 2026-10-15: contour_direction plans every glyph before its first edit and skips
  (and reports) collapsed closed contours instead of raising after partial edits.

- 2026-10-15: Review round 2 (RR-examples). `apply_reviews` requires an existing
  evidence root and resolves every evidence selector to the reviewed file's record.
  contour_direction tests nesting exactly on the Bézier segments (recursive
  subdivision) instead of a 16-step flattening.

- 2026-10-15 (R046): DEPENDENCIES.md records the dependency re-evaluation (no host
  packages; recipes import sibling workspace packages; dev tools via uv).

- 2026-10-15: Review fixes (R-examples). Native acceptance is now bound to its run:
  `tools/native_cleanroom.py` hashes each port's dependency closure (own files, ports
  it loads, launcher package) before it runs and records the examples commit, a dirty
  flag and revision stability; `tools/record_native.py propose|apply` refuses
  incomplete phase envelopes, unclean teardown, resets, host-touching blocked ports,
  closures that differ from the run commit or the working tree, dirty or unknown run
  commits and a driver that differs from the run commit. All 187 clean-room records
  re-run at f358589 (127 passed, 60 blocked verified; workspace evidence
  `examples-cleanroom/review/`). `tools/catalog_reviews.py` resolves review citations.
  Recipes: empty-GLYPHS guards for round/contour menu entries, curve-aware contour
  direction, exact outline bounds and current master for tabular figures
  (`glyph_names=[]` is no work), finite bounded kerning values.

- 2026-10-15: All nine recipes also pass when run the way the Scripts menu runs them
  (file executed as `__main__` with menu constants filled in a temporary copy; workspace
  evidence `examples-recipes/menu_route.py`, `menu-*.json`).

- 2026-10-15: Mouse/keyboard/drop checks for the 22 clean-room ports without state
  controls (workspace evidence `examples-cleanroom/events_cleanroom.py`,
  `events-final.jsonl`): 20 passed, 2 skipped by reason.

- 2026-10-15: Native acceptance of all 187 clean-room records in FontLab 9.0.9783
  (127 implemented pass launch/inspect/close with clean owned teardown, 60 blocked
  raise their reason without host access), recorded by the new
  `tools/record_native.py` (validates every entry against its evidence and the
  current port files; refuses stale proposals). 148 implemented records now carry
  native passes. Five mainwindows ports pass `QKeySequence` to `setShortcut`.
  `tools/native_cleanroom.py`: `--fontlabapp-src`, `--reset-stale`, a session
  reset after any unclean port, transport-safe descriptor checks, robust owned-object
  traversal, and a resolvable `fontlab-remopy` source. Interactions (workspace
  evidence): 106 passed, 21 skipped by reason.

- 2026-10-15: Add nine FontLab 9 recipes in `examples/recipes` with native drivers
  and `tests/test_recipes.py` (TypeRig- and Glyphs-inspired, reimplemented).

- 2026-10-15: Integrate all 187 independent clean-room receipts (127 implemented,
  60 blocked) with reviewed Apache-2.0 replacement grants and spec hashes. Preserve
  immutable original provenance and archived resource metadata; regenerate source
  projections/INDEX and the manifest hash without reading originals. Current total:
  148 implemented, 151 blocked; 127 replacement implementations remain native
  unexecuted, with only 21 unchanged non-official native passes retained.

- Replace relocated-file absence assertions and obsolete implementation-specific
  tests with receipt, public-launcher and independent behavioral coverage. Keep
  shared/native-boundary and unchanged non-official tests active. Add
  `tools/native_cleanroom.py`: bounded per-phase Remopy calls, exact-checkout
  imports, sys.path restoration, blocked zero-side-effect checks, owned native
  destruction checks and JSONL/summary output. Native acceptance runs separately.

- 2026-10-15: Relocate all 187 official demos to the private archive at `040b2e8`.
  Remove 431 archived source/resource/notice files after hash and dependency
  checks; remove stale compiled caches too. Preserve source provenance and add
  archive/spec pointers with `clean_room_pending` state and no removed-file
  licence or current native-pass claims. Publish 187 behavioural specs plus their
  index; keep original-reading checkers private. Regenerate source/index states,
  reject pending launches before host access and resume tests by catalogue state.

- 2026-10-15: Reconcile all 148 implemented native acceptance records with exact
  evidence files, line/JSON-pointer selectors and hashes; retain 151 unexecuted
  blocked records. Review 17 uncertain candidates and 69 shared-file owners with
  reproducible inventory overlays. Add 146 per-file non-official licence and
  attribution records; preserve pyqt-official licences and expose 14 resource
  grant gaps. Keep source ports, examples and reference trees unchanged.

- 2026-10-15: Correct owned-path enforcement to apply only to writes. Allow
  bundled assets and user files as read sources across codecs, editors, image
  loaders, address books and settings imports; settings edits still use owned
  copies. Isolate default test temporary files in pytest directories and restore
  the late-close test hook in finally. Add read/write regression and source-audit
  coverage; no commit.

- 2026-10-15: Normalize PythonQt tuple-valued recent-file settings; confine
  file-writing ports' open/save/export paths to their owned temporary directories
  with visible refusal messages. Keep standarddialogs file selectors non-native
  and non-modal. Remove exact owned temporary directories after window close
  callbacks, with object/path/directory-identity checks and retryable cleanup.
  Add 33 regression cases and strengthen the shared doubles and teardown checks.
  Native reacceptance remains pending; no commit or evidence-directory edits.

- 2026-10-14: Fix native screen selection in QPA windows and screenshot; use
  static screen enumeration instead of the null primaryScreen property. Compare
  name/geometry and cover native property semantics and screen aliases in doubles.

- 2026-10-14: Account for the remaining 97 requested entrypoints (94 QtExamples
  and three numbered chats): ten owned PythonQt implementations and 87 precise
  blockers, all native acceptance unexecuted. Extend existing Demo, IPC, worker,
  localhost and doubles infrastructure; preserve QWindow painting, style UI/assets,
  maps, loopback, asynchronous suggestions and three chat delivery variants.
  Record GPL-3.0-only/MIT evidence, exact resource hashes and per-entry native
  checklists. No binding/dependency installation, TODO completion or commit.

- 2026-10-14: Account for all remaining 74 official entrypoints: 16 PythonQt
  implementations and 58 precise capability/dependency blockers, native acceptance
  unexecuted. Preserve 14 exact UI/XML/XSD copies, per-source licences including
  GPL docstrings and Denviso HPND, and all 128 previous port records. Extend the
  existing Demo/doubles/tests, README launch table and per-port controller guide;
  retain owned IPC peers, tracked UI connections, standalone Designer widgets,
  real painter/OpenGL comparison and native XML schema validation. No new
  dependencies, commits or TODO changes.
  Exact offline gate: 685 tests pass; scoped Ruff and Python 3.11 checks pass
  for all 78 changed Python files, with provenance and whitespace checks passing.

- 2026-10-14: Defer storageview volume enumeration after the controller reported
  the five-second native launch deadline; cache tuple results and expose loading.
  Audit all 142 port Python files; defer fetchmore fixture writes/directory scans
  and dirview root setup using tracked, cancellable owned timers. Add eight
  regressions for deferred startup, tuple/empty/error cases and early close.

- 2026-10-14: Implement 27 further official itemviews, graphicsview, drag/drop and
  network ports with 15 exact assets, per-file notices and unexecuted native states.
  Extend the existing Demo/WorkerDelivery/doubles/tests and per-port controller
  guide; retain scoped factories, numeric DOM IDs, async PDF/UI, component geometry
  and cancellable owned localhost servers. Preserve actual Qt fortune framing;
  no external hosts, proxies, broadcast or host settings/cache writes. No commit
  or TODO changes; native virtual dispatch/rendering/teardown await the orchestrator.
  Exact offline gate: 572 tests pass; 30-file Ruff/3.11 checks and provenance audit
  pass, with all 101 prior manifest records preserved.

- 2026-10-14: Fix orderform retaining a void addAction result by keeping its
  explicit tracked QAction before menu insertion. Audit every port/helper,
  enforce native overload returns in doubles and add 11 regression cases;
  offline suite passes 485 tests. Native orderform rerun remains required.

- 2026-10-14: Account for all 29 batch-6 widgets/mainwindows/painting/richtext
  demos: 28 PythonQt implementations and a precise QTextObjectInterface blocker.
  Preserve 48 original resource copies, GPL-compatible headers and actual file
  notices; extend existing tracked ownership, async colour/print helpers, strict
  Qt doubles and per-port native checklists. Settings/style/quit remain scoped
  to owned UI; native acceptance is unexecuted. No TODO changes or commit.

- 2026-10-14: Fix native easing enum/value-class dispatch in three batch-5
  ports; audit colour/cursor/fill boundaries across all ports and enforce the
  exported value types in doubles, with 14 additional regression cases.

- 2026-10-14: Account for all 16 batch-5 official demos: implement 15 animation,
  graphics-view, desktop and worker ports; block shared memory precisely because
  the host omits QSharedMemory.detach and a documented Python byte-buffer API.
  Retain 45 byte-identical assets and original source notices; native acceptance
  remains unexecuted. Two explicit original GPLv3 alternatives are selected;
  fourteen BSD/GPL collection scope reviews remain unresolved.

- Extend existing official ownership/tests/doubles with cancellable Python
  producer/consumer and Mandelbrot delivery, native animation/state relays,
  component geometry, inert screenshot/tray startup, owned asynchronous file
  saving and complete per-port controller checklists. No commit or TODO change.

- 2026-10-14: Implement 18 further official PythonQt ports: drag/drop, lighting,
  item views and address-book parts 1–7, with 15 exact resources. Extend the
  existing manifest, launch table, official tests/doubles and native checklists;
  all new native acceptance states remain unexecuted. Retain per-file BSD source
  notices with the collection GPLv3 terms and unresolved scope.

- Replace stream/wrapper arithmetic, Python model pointers, custom PyQt signals,
  modal dialogs and user-file pickle I/O with native QVariant buffers, numeric
  index IDs, tracked timers/callbacks and owned temporary address-book files.
  Keep failed cleanup guards queued so active drag sources cannot be deleted.

- 2026-10-14: Preserve QMainWindow.centralWidget() in icons and i18n by renaming
  Python fields to \_central_widget. Audit all official ports for native slot
  shadowing; add strict double and AST regressions, including inherited methods.

- 2026-10-14: Fix controller-reported official-port failures: remove unsafe Qt
  wrapper arithmetic, release only explicitly declared Python fields, replace
  native constructor keywords with setters, and use QByteArray.data() for bytes.
  Harden doubles to reject wrapper arithmetic, null native properties, constructor
  keywords and implicit QByteArray conversion; add AST and interaction regressions.
  Native reacceptance and licence reconciliation remain pending.

- 2026-10-14: Port 23 official pyqt/examples demos to injected PythonQt, covering
  dialogs, layouts, main windows, painting, tools and widgets. Preserve original
  source identities and 107 byte-identical resources; native acceptance remains
  unexecuted for all 23 and no existing acceptance records are changed.

- Retain the original BSD headers alongside the GPLv3 collection terms and record
  their unresolved scope in the manifest and official-source notice.

- Add tracked asynchronous dialogs, owned temporary settings, scoped styles and
  translations, cancellable chunked file search, dynamic menu disconnection and
  explicit painter cleanup; fix inherited negative layout indexing, regexp
  escaping and false-string boolean conversion. Add per-port native checklists
  and strict exported-member doubles with interaction/failure tests.

- Add original insight ranks 13–18: owned QUiLoader form, cancellable worker
  queue, scoped sample console, idempotent owned menu/action tokens, sample
  QUndoStack commands, and existing compiled wrapper/native slot exposure.

- Expose controller controls, fail clearly for absent host classes, and register
  second-batch native acceptance as unexecuted without changing first-batch states.

- Add tracked dynamic action disconnection, hardened form/menu/undo doubles and
  interaction/failure tests; exercise both glyph-properties toggle directions.

- 2026-10-14: Fix controller-reported insight launch failures: native PythonQt
  wrappers reject new Python attributes. Move controls from windows to
  ExampleHandle, clear them before owner deletion, and seal native doubles while
  allowing Python subclass fields. Audit second-batch ports/editor/chat helpers;
  their custom fields already belong to Python subclasses. Add regression tests.

- 2026-10-14: Survey all 895 PythonQt reference files in 29 manifest source
  entries; add a ranked, categorized guide with numbered citations, licence
  evidence limits, existing coverage and controller native checks.

- Add twelve original Apache-2.0 insight examples with named launch/inspect/close,
  tracked disconnection and rollback for partial owned builds. Cover models,
  timers, contour painting, scoped input, properties, persistence, errors, docks
  and scenes; no runtime dependencies or changes to reference/catalog inputs.

- Register insights separately with native acceptance unexecuted; test owned
  interactions, manifest citations, build failures and disconnect-before-delete.

- Track and disconnect every port-owned PythonQt signal before native teardown,
  including gallery string-signature connections, editor prompts/actions, chat
  timers/input/destruction, and the existing Signals and Slots port.

- Stop timers/workers first; release callbacks, inspection/model references,
  gallery child attributes and editor/chat subclass closure cells before closing
  alerts and the native owner. Add connection inventories and teardown-order tests
  following the controller-reported gallery SIGSEGV; native reacceptance pending.

- Port numbered examples 02, 07, 09, 10, all three 11 entrypoints, 12, 13 and
  14 to injected PythonQt QtCore/QtGui; native acceptance remains unexecuted.

- Add explicit blocked QML (06), fbs/PyQt6 executable (08) and QtSql/database
  (15 plus initializer) records, with exact catalog identities and host reasons.

- Preserve five required assets byte-for-byte; retain gallery BSD notice with
  unresolved license review. Record painter sound capability limitation.

- Scope styles to owned UI; add asynchronous editor prompts, UTF-8 file actions,
  GUI-thread chat delivery and worker join cleanup. Extend boundary/hash tests.

- Exclude deferred function, async-function, method and lambda bodies from
  entrypoint evidence; retain definition-time expressions and class execution,
  with complete imports/API/capability extraction unchanged.

- Return portable inventory errors for output directory/file failures. The
  complete pinned catalog, classifications, hash and four-port state are unchanged.

- Read both launcher catalogs explicitly as UTF-8 in FontLab's ASCII-default
  embedded Python; preserve all Unicode metadata and source/resource bytes.

- Close/delete the Designer QFile when QUiLoader construction fails, with
  regression checks for constructor cleanup and ASCII-default Unicode lookup.

- Implement four original numbered examples as direct PythonQt ports: QLabel,
  QVBoxLayout, Signals and Slots and Qt Designer; preserve required UI bytes.

- Add import-safe named host launcher, retained native handles, JSON snapshots,
  scoped `OwnedWidget` cleanup and an ordinary Remopy example.

- Record individual MIT review, source IDs/hashes and pending native acceptance
  in a separate manifest without altering the complete static catalog.

- Catalog both complete pinned collections: 1,569 original files, 465 Python
  files, every resource and both case-distinct matplotlib source names.

- Add deterministic stdlib inventory tools, static source/API/resource analysis,
  conservative license evidence, planned port mappings and categorized navigation.

- Verify receipt/source mismatch failures and complete catalog coverage with
  19 tests; retain pending implementation, license review and native acceptance.

- Verified the first four source-loaded ports in actual FontLab, including alert dismissal/repeat, Designer results and observed owned-object teardown; preserved complete remaining collection scope.

- Removed the three PyQt Thread chat ports and their network helper (owner decision); they contacted a third-party chat server.

- 2026-10-15: Repair native official-port interaction boundaries: explicit sender
  bindings across every port, coordinate-owned spreadsheet formulas, exact native
  state-transition signals, checked localhost UDP addresses/writes, document
  modification notifications and destruction-aware delegate editor inspection.
  Retain/resolve Python graphics objects after native item retrieval and expose
  Elastic Nodes' center control. Preserve original CounterLabel offset semantics.
  Add 22 regression cases with stricter native doubles; native reacceptance pending.

## 2026-10-15 — workspace plan and checklist reconciliation

Completed repository scope archived after reading WORK.md and checking the
workspace evidence. Workspace release/integration gates remain in the parent
PLAN.md. Historical verification limits below remain part of the record.

### Archived PLAN.md

# Plan

No open work; completed items are in CHANGELOG.md.

Standing scope notes: blocked records stay in the denominator (R004). Removed as not
feasible (workspace DECISIONS.md D8): implementing the missing Qt modules in FontLab's
PythonQt (QML/Quick, WebEngine, Charts, multimedia/GStreamer, QtSql drivers, D-Bus,
matplotlib's Qt backend), and interactions that would use the user's clipboard,
screen capture or system tray.

### Archived TODO.md

# Tasks

No open tasks.

- Add all13 packaged GetGo lessons with99licensed fixtures and shared App detached reports; source/artifact checks pass, native acceptance remains pending.

- GetGo candidate: correct sixteen-menu guide, matching App prerequisite and distributed native-checker namespace. Native verification remains pending.

Issue120 W1 integration candidate: 16 practical and 494 preserved-source menu facades consolidated without copying/executing archive bodies. Native and distribution acceptance remain pending.

## Issue120 current documentation Z5

The current 510-menu source catalogue is separate from the historical 42-page export. Retained manifests are validated before replacing accepted output, without running legacy exporters. Eighteen first-party Apache-2.0 insight listings are frozen inert text with hash/licence manifests. D21 intentional legacy deletions are preserved. Safe hash-named build snapshots prevent parenthesized filenames disappearing through codeinclude.

## Issue120 documentation quality Z7

Documentation SDK tests now live under tests_docs and run in the locked documentation environment. Runtime tests stay on Python3.11. The real push gate combines both measurements without exclusions or a reduced threshold. No runtime menu body changes. All199lesson tests (including four legacy/lesson namespace orders),1993current root tests and5SDK tests pass. EXAMPLES_LEGACY_API_SOURCE selects only the reviewed read-only first-party legacy API; it does not redirect the current suite. Audit controls reject historical script and native-module execution. D21 deletions remain intact.

These local gates do not establish native/font/history/reopen or site-publication acceptance. Exact commands and retained failures are in the parent verification/issue-120/docs-quality-z7/.

## Issue120 Z10 — complete part2 glyph sorting/filtering candidates

Adapt both basic/custom part2 source/proxy workflows to the complete current
font's names, all Unicode assignments and local modification dates. Shared App
Table/Query, Qt controls and owned model lifetime keep all three pattern modes,
independent case switches, Basic key-column/native QRegExp, Custom first-two-
column OR/inclusive dates/angle-tail ordering, both views and modeless Close.
Raw demonstration records are replaced; initial dates are unrestricted and date
limits explicit. Custom's ignored column control stays visible and disabled.
Two immutable source-index identities now route to practical Models commands.
Original bodies/resources and all other menus stay untouched. Distinct part3
contracts remain pending. Qt5/Qt6 and metadata-shaped tests are offline evidence;
native PythonQt callbacks/read/cache/font/history/save/reopen and publication/
integration/release gates remain open under D25. No original numerator changes.

Z10 documentation output: `./build.sh --offline` now renders into `.build/site`,
separate from retained authored guides in `docs`. Two successive real clean
builds preserve the guide bytes. The earlier default overwrote those guides in
the isolated test checkout; their exact branch bytes were restored and the first
render retained as evidence. No canonical owner path or live site was changed.

## Issue120 Z11 — complete part3 typed-date workflows

Both official part3 Basic/Custom models now adapt complete current-font metadata
through shared App controls. Typed QDateTime cells, locale short-date matching,
native QRegExp syntaxes, inclusive calendar-day limits, case-sensitive email-token
text comparison and original ISODate ordering remain distinct from part2. Data-
specific demo filters become full-font snapshots with explicit optional limits.
Read-only models, Refresh/refusal and all completion routes keep owned lifetime.

Tests exposed two timestamp-reader defects: displayed local dates assumed an
already-local stamp and the source fence lost within-second changes. A local
copy and native epoch milliseconds now preserve the intended observations. An
optional immutable epoch channel keeps exact typed-cell instants (including DST
folds); Basic retains millisecond ordering, Custom retains its source comparator.
No new native font API, writer, original-source execution or live install is used.
Standalone tests do not establish actual PythonQt/font/cache/history/persistence
acceptance. All original/native/integration/distribution/publication gates stay open.

## Issue120 Z13 — complete read-only Simple Tree Model pair

Both archived part2/part3 read-only tree entrypoints now show complete current-
font glyph metadata through a generic immutable App tree and injected Qt model.
Each glyph keeps font order, every Unicode assignment and its local modification
date; missing values stay explicit. Expand/collapse and cell selection are
read-only. Part2 retains fixed columns, noneditable EditRole text, row/column
status and File > Exit; part3 retains DisplayRole-only text and parent-item
column counts. Their separate editable-tree entrypoints remain outside this pair.

Source-specific synthetic outline/default.txt loading becomes structured native
metadata input, using the existing source-fenced reader. Capture and model
construction share one deadline. Refresh replaces the entire model and selection
owner; failure removes all results. Model virtual failures are contained and
obsolete callbacks become inert. All completion routes release owned resources.
The raw sources/resources are preserved and never executed or packaged here.

Requires reviewed unpublished App>=0.2.57.dev0 through Fly. Standalone Qt model
tester/view/lifecycle checks and ordinary artifacts do not establish PythonQt
virtual dispatch, native getter/font/cache/history/dirty/save/reopen acceptance.
Native D25, integration/distribution/release/publication and the full original
goal remain open. No new native API, writer or live installation is used.

## Unreleased — Issue120 Z16

- Adapt the complete part2 Calendar Controls workflow to current-font modification dates through Fly and shared App UI. Keep all original controls; synchronize defaults/limits and repair dark date-surface readability. Preserve the distinct part3 source and all original bytes. Native qualification remains pending.

## Unreleased — Issue120 Z17

- Adapt the distinct complete part3 calendar to current-font dates via Fly and App. Preserve every locale, seven week starts, source ranges/styles and independent first-Friday/May1 rules; clear stale owned marks. Share mechanics and lifecycle while retaining the full part2 policy/public paths. Native qualification remains pending.

## Issue120 Z20 — complete glyph-name completion pair

Implement both distinct part2/part3 custom-completer workflows over the complete
current-font glyph-name snapshot. Share injected Qt editor/model ownership in
App; preserve each original key, focus, suffix and menu policy. Use Qt itself
for case-insensitive sorting before completer binary search. Refresh keeps the
draft and discards stale vocabulary on failure. About information appears in
the modeless status area; Vocabulary names are escaped plain data. Disconnect
faults retain ownership and refuse Close for retry. Every ordinary completion,
parent destruction, setup failure and queued callback is owned and fenced.

Requires reviewed unpublished App>=0.2.63.dev0 through Fly. Originals/resources
remain read only, unexecuted and unbundled. No native font/selection/history/
preferences/file/Output writer or live install is added. Full installed PythonQt
behavior and complete font/cache/history/dirty/save/reopen preservation remain
pending D25, as do every original issue120 integration/distribution/publication
gate. Source and artifact checks do not constitute native acceptance.

Z20 visual acceptance caught the preserved part2 one-pixel completion popup. A tests-first content-width repair now applies the existing Qt popup-size calculation to both variants; key/focus/insertion policies stay distinct. Retain the initial candidate/renders and repeat final full/source/ordinary-install/Qt5 gates with artifact v2. Native qualification remains pending.

- Retain full reviewed MaterialX/Lunr MIT texts beside Apache-2.0; complete transitive frontend notice/publication review remains pending.

## Issue120 Z23 — complete editable glyph-tree pair

Implement both original editable-tree controllers over full local glyph metadata. Retain distinct sibling/child/column positions, text/QVariant values, header/default labels, part3 key sequences/mnemonics/separators, selection action enablement/status and ordinary delegate editing. Shared App model/view/editor/signal mechanics stage complete replacement views before releasing the current draft. Refresh refuses edited-draft discard; Reset Draft explicitly requests reload; capture/setup faults preserve the prior draft. Failed disconnects retain exact owners. Close button retries control/editor failures; terminal failures retain the destruction tombstone and use window Close. Every ordinary completion, parent destruction, constructor fault and queued callback is fenced. No original body/resource is executed or bundled. Requires reviewed unpublished App>=0.2.66.dev0 through Fly. Native PythonQt and full font/getter/cache/history/dirty/save/reopen, integration/distribution/docs/release/publication gates remain pending D25.

## Issue120 Z24 — browser notices

Add source-bound full texts and provenance for named frontend components, including transitive JavaScript dependencies, icons, shared theme inputs and external font responses. Keep the full transitive/publication review explicitly open; runtime assets and retained archives are unchanged.

## Issue120 Z26

Preserve exact upstream notice bytes through Git filters, fresh checkout and archives; add a CRLF distribution regression. Source manifests and pending publication scope remain unchanged.

## Unreleased — isolate temporary notice repositories

- Clear Git's documented repository-local environment for temporary notice
  distribution commands and bound each child call to10seconds.
- Exercise inherited hook context with both default and alternate parent indexes;
  require byte-exact preservation of parent config, refs, index, objects, files
  and caller environment. Keep every notice/filter/checkout/archive assertion.
- Preserve all upstream notice payloads and existing attributes/manifests.
  Source-only correction awaits fresh independent review; no new commit/push.

## Issue120 curated practical menu delivery

`Scripts/` now contains 28 reviewed practical facades in one category level;
482 remaining archived dispatchers leave the active menu. All 494 historical source
identities remain in the unchanged rescue index. Twelve mapped adaptations stay
native-pending/original-workflow-unaccepted; 482 other identities remain backlog.
Exact retired wrappers remain in private recovery. No archived body is executed
or distributed. Complete reviewed Lessons source/resources already remain under
`lessons/`, including 16 packaged menus and 99 licensed GetGo fonts.

Validation: 544 current menu/docs tests, 199 Lessons tests, actual canonical App/Fly
and Lessons public dispatch for 28 facades / 56 launches, strict local documentation
and 28 exact rendered menu source checks. Native PythonQt/font/history/lifecycle/
save/reopen acceptance and release/publication remain separate gates.

## Issue120 N40 — spacing worksheet menus in the curated tree

Add exactly the reviewed framed and frameless Glyph Spacing Worksheet facades to
the curated 28: 30 current menus, 14 mapped adaptations and 480 historical source
identities still awaiting implementation. Preserve the original 28 menu bytes,
all Lessons sources and provenance, the 494-identity rescue index and existing
licence bytes. Append the complete reviewed worksheet source attribution and
licence; include the exact source guide and regenerated current source pages.

These lazy Fly facades require App>=0.2.70.dev0 and are verified with the private
combined App0.2.73.dev0 artifact. Native acceptance remains 0/432 pending; no
FontLab execution, live installation, release or publication occurs here.

## Issue120 N56 — complete glyph-name pattern laboratory candidate

Retain the complete clean-room Pattern Matching Inspector as a useful modeless glyph-name rule authoring tool: editable native histories, four QRegExp syntaxes, case/minimal matching, escaped literals, UTF-16 positions/lengths and all captures. Add complete captured glyph names and ordered batch capture inspection through existing owned capture mechanics. Share only injected native Qt evaluation, controls and owned lifetime in App. Drafts remain local; no font/selection/history/preferences/file/Output writer or live install is added. Source/artifact/standalone checks are distinct from native PythonQt/getter/cache/history/dirty/save/reopen acceptance, which remains pending.

## N79: both elastic-node component dependency graphs (.83 candidate)

Retain the distinct part2/part3 force laws, fixed nine-node graphs, node/edge
geometry/paint, keyboard/wheel controls and timer policies. Current-font mode
reads all current-master glyph component names twice; repeated/cyclic/missing
references and isolated/unencoded glyphs remain in source order. Drag/shuffle
change only local coordinates. Refresh clears stale captures, Stop Motion stops
both timer forms, and actual drag state guards Close. No font writer runs.

Focused tests first failed with the missing new module; subsequent pure-model,
SDK-shaped rejection and actual standalone Qt widget tests pass. Exact expanded
commands/results and final ordinary artifact/whole-module evidence are retained
in workspace verification/issue-120/elastic-component-graphs-z32. Existing source
bytes and both original hashes remain preserved. Native FontLab acceptance is
pending; no canonical write, live install, push, tag, release or publication.

## Unreleased — spinbox family candidate

Add both complete retained spinbox profiles as selected-layer metric/proof-cost
and whole-font revision worksheets. Keep all numeric/date/time/format controls,
precision and distinct special-value/stepping semantics. Local drafts only.
Source, actual Qt5, package and coverage verification recorded in WORK.md;
native FontLab acceptance remains pending. App0.2.88.dev0 is reserved.

## Unreleased — combined spinbox integration0.2.90.dev0

Add both complete spinbox worksheets to the reviewed.89graph/kerning/pattern
union. Preserve all238prior App runtime files,33prior Examples menus and
106Scriptmix menus. Carry the independently reviewed N95time-editor hidden-date
repair from original.88commitf29d401. Native qualification remains pending.

## Paired slider spacing-offset previews (.95 source candidate)

Both original slider workflows now preview left+offset/right-offset against
immutable selected-layer geometric margins with unchanged advance. Complete
controls and distinct native feedback remain; part2 initial orientation now
matches its label. No font writer; native acceptance remains pending.

## Unreleased — Glyph Character Map pair

- Add both original reference-font character picker profiles with complete controls, drawing, insertion and explicit copy actions.
- Report full current-FontLab Unicode coverage, duplicate assignments and ordered proof occurrences; refresh clears stale results.
- Refuse isolated surrogate insertion/copy explicitly and retain owned signal/painter cleanup. Native qualification remains pending.

Added complete paired Find Files practical workflows; bounded read-only streaming searches and owned nonmodal UI.

- Private .159 combines both complete reviewed reference Image Viewer profiles and their source-distinct zoom/Fit/printing, modal/asynchronous dialog and lifetime policies; native printer/OS and whole-font qualification remain pending.

- Add both complete font reference Image Viewers: original Open/zoom/Fit/normal/printing and owned asynchronous dialogs through App/Fly. Native acceptance remains pending.

## Issue120 Z27 — Glyph Spacing Worksheet pair (unreleased)

Independently implement both complete spinboxdelegate profiles through lazy Fly/App entrypoints. Preserve all four rows/eight cells, profile-specific storage/headers/frame/sizing and native delegate events. Add complete selected-layer baseline/candidate reports, atomic Refresh Selection, exact Reset Factors and owned Close/error/destruction handling. No font writer or original body/helper execution. Native FontLab/PythonQt, complete getter/cache/history/save/reopen acceptance and publication remain pending.

Tests and exact commands/exit receipts are recorded in WORK.md and the workspace spacing-worksheet-implementation-z27 evidence. Original identities/resources and other menus remain preserved. No canonical/live install, tag, commit or push is included.

## 2026-11-07 — current icon path-tuple inventory correction

Correct the current icon metadata to 45 observed ordered SVG path tuples: 43 exact installed MaterialX icon path-tuple matches and two unmatched Lucide tuples attributed by the existing pinned SCSS references. The additional installed match is Font Awesome's version caret-down. Its unchanged CSS header identifies Font Awesome Free 7.1.0, Fonticons and CC-BY-4.0 icon terms; the full notice already exists. The official NPM caret SVG has different raw path bytes, so no unmodified-primary SVG, whole-geometry or optimizer-recipe equivalence is claimed. The old known-candidate 42-match review remains historical.

A new regression derives the tuple set from actual HTML/CSS, scans the four installed icon families, checks the unmatched CSS references and caret header, and compares source/generated inventories. It failed against the prior 44 count, then passed with the corrected metadata. All 42 current pipeline tests and complete strict/independent exact-lock output byte/mode checks pass. No runtime, menu hash, generator, dependency, vendor asset, full notice or historical source pin changed. Normal delivery hooks, independent review, actual source/main/output CI and eligible live publication remain separate; no native or installed-product acceptance is added.
