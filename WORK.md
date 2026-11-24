---
this_file: WORK.md
---

The documentation build now pins fly-january 0.2.1.

## 2026-11-23 — fly-january documentation theme

The local and CI builds both use `src_docs/mkdocs.yml`. The site uses
fly-january 0.1.1 and the FontLab menu and footer. The menu label is
“Python examples”. MaterialX still handles English search and code copying.
The hash-locked build produced 299 HTML pages, including all 188 menu entries.

| Check | Result |
| --- | --- |
| `./build.sh --offline` | Strict build passed without warnings on Python 3.13.18. |
| `sh src_docs/build.sh` in the docs environment | Strict CI entry point reproduced all 413 files byte for byte. |
| `python -B -m pytest -q -p no:cacheprovider tests_docs` | 60 passed, including all 316 subtests. |
| `python -m unittest discover -s tests_docs -p 'test_pipeline_*.py' -v` | All 43 CI tests passed. |
| Core and offscreen Lessons tests together, with branch coverage | 675 passed, 83.64% Lessons coverage, 18 Qt deprecation warnings. |
| Lessons-only invocation in AGENTS.md | All 204 tests passed. Coverage of 57.23% fell below the 80% threshold. |
| `ruff check --no-cache Scripts` | 192 findings in unchanged menu scripts. |

Generated HTML and assets were checked locally. Browser verification remains
with the orchestrator.

## 2026-11-18 — Issue 271 generated installer candidate

Regenerated `install.vfpy` with Instamix 1.0.18, preserving project declarations and
runtime source. Exact reviewed-template byte parity and import-sentinel/wheel-order smoke checks pass. No repository-specific installer test was selected.
Task-owned graph impact/change analysis cannot resolve an index; structural caller
checks supplement this unavailable evidence. Full repository delivery gates,
independent cohort review and native qualification remain pending. No owner install ran.

## 2026-11-19 — Issue 271 Examples test qualification

The viewer floor test now checks release tags reachable from the reviewed App
checkout's HEAD. Retained pre-squash tags no longer determine its result.
The four floor tests, 471 host tests with paired App/Fly and offscreen PySide6,
and 60 documentation tests pass. All 204 Lessons tests pass with the published
Fly and Pens wheels. The separate Lessons suite reaches 57.34% combined
coverage against the existing 80% gate. Ruff reports 192 inherited menu
diagnostics and passes on the changed test. The integration successor needs
an upstream baseline for the installed hook.


## 2026-11-14 — Functional work order documented

Carried from the owner checkout in the Issue 258 cleanup. Documentation-only; no runtime, installed or native checks ran.

Next: reconcile WP10/WP11 labs, Lessons entrypoints and compatibility launchers with the current App/Scriptmix/Fly tuple; defer the complete profile/native matrix after focused route checks.

## Task 6c — behavioural coverage (2026-11-17)

Added 166 behavioural cases in six test files: real offscreen widgets, input,
painting, state transitions, persistence and bounded workers, with scoped host
and transport fakes. No production edits or coverage configuration changes.
All 111 listed gaps and all 128 changed production modules reach at least 80%
combined statement/branch coverage, zero excluded lines. Full CPython 3.11.14
pytrace suite: 461 passed in 15.75s.
Exact uv dependency resolution remains blocked by cache permissions/PyPI DNS;
verified fallback uses installed dependencies. Native/hardware/live socket checks
remain separate. Before/after table: workspace evidence `WORK/issue257/task-6c/report.md`.
Deleted the resolved `.coverage-gaps.txt`.

## Task 6b — permissive restoration (2026-11-17)

Restored 66 further historical examples: 52 previously excluded by category and
14 previously misclassified as unavailable. All 124 requested rows are resolved;
58 remain concrete host-capability skips. New sources are 62 Apache-2.0 and four
MIT; no GPL body was restored. README and the generated source catalogue now
cover 188 menus. Full 313-source inventory: `.task6b-report.md`.

Controller fallback gate: 295 passed on CPython 3.11 arm64 with installed PySide6.
The exact uv gate is blocked before collection by the unwritable default cache,
then DNS with a repo-local cache. First SPDX/attribution and compilation checks
pass for all 66 new scripts. Separate review prompted callback containment,
visible-window tray control and explicit Qt argument fixes. No native or installed
acceptance, hardware OpenGL, successful network exchange, site build or delivery
is claimed. Localhost bind is denied by the sandbox. No commit/push/tag.

## Task 6 — menu cleanup and drawing examples (2026-11-17)

Removed obsolete issue/provenance tests and ledgers, their dead tooling and 48
compatibility menu launchers. Kept current functional checks and added a compile
smoke check over Scripts, examples and lessons. Removed the unused docs-export
provider while retaining the standalone site and historical authored guides.
README is 76 lines. Current catalogue source pages cover all 122 menu scripts;
uncommitted source bytes have hashes without fabricated immutable links.

Restored 39 licensed visual demos (29 Apache-2.0, 9 MIT, 1 BSD-3-Clause) and added
22 new Apache-2.0 drawing demos. The complete 313-file restore/skip inventory and
all deletion paths are in task-6-report.md. Shared restored controls use the
packaged Lessons runtime and current App ownership. Independent source review
caught and verified fixes for close-time widget disposal and editor save paths.

Verification: full core suite on CPython 3.11 arm64 passed 218 tests; supplemental
docs source/build-invocation checks passed 16. Drawing checks include real
offscreen rendering, PNG encoding, scene items and widget disposal. Required
uv dependency resolution cannot fetch pytest because DNS is unavailable; the
3.11 run reused installed pytest via sys.path. Exact-lock offline site build is
blocked by uncached babel==2.18.0; system-tool fallback failed the unchanged
vendor asset check. Generated docs/ remains the original committed output.
No native FontLab, installation, publication, commit, push or branch change.

## 2026-11-15 — Shared installer source alignment

Copied the reviewed shared installer exactly: dependency constraints and managed origins remain protected; inactive conditional dependencies are filtered before sibling execution in the resolver target Python. FontLab imports remain standard-library-only. Package identity, runtime APIs, dependency declarations, scripts, bundles and legal files are unchanged. The docs root remains non-package; its existing scripts/curated and nested-package distribution contracts are unchanged.

Focused checks: 1 passed in 0.02s. This qualifies the local source candidate only. Independent review, combined-main/full delivery gates, genuine release/downloads, installed provider closure and admitted FontLab/native workflows remain separate. No owner-folder installation or native operation ran.



# Current round — documentation repair delivery ledger (2026-11-14)

Independent source, controller and final delivery reviews accept the guarded
documentation-test repair at source/main/hook/CI scope. Source X is
`fb4cce48c1df2676c0ea52d6428c586f905d84a6`; generated main Y is
`039c3d06c42bc0fc5c8febaa1118645edaf96ace`, whose sole parent is X, changing only
`docs/sitemap.xml` and its gzip. The qualification log binds exact X to Y.
Documentation run 43540339178 and pin-freshness run 43540339165 succeeded for X.
Existing public Pages workflows succeeded for X and Y; these metadata checks
are separate from browser/live-route acceptance and private-site holds.

The source repair retains WORKTREE versus INDEX, the disabled-refresh guard,
all existing assertions and complete 313-file cross-date hashes. No HEAD-based
comparison was accepted. Full controller manual checks passed 2,017 core cases
with 92 skips, 498 derived with seven skips, 204 Lessons and 58 documentation
cases. Runtime total is 2,719 passes/99 existing skips with exact reviewed IDs
and results. Lessons combined coverage is 95.989%, zero exclusions, unchanged
80% gate. Strict generation reproduced 313 files at its qualified dated epoch.
Target Ruff passes; the same 72 inherited Scripts findings remain, exit 1.
The bounded graph response was LOW; whole-flow omissions remain unresolved.

The first ordinary hook passed core 2,013/96, then failed before derived tests
because App's declared local Pens prerequisite was missing. A genuine Pens
1.0.5 clone at `e80672ff2d51e2fec77f4b73f0c7e01d93b9a37f` supplied it.
The unchanged hook retry passed core 2,013/96 and derived 498/7, tests-only with
zero selected changed production modules; the nonforce push succeeded. Hook
individual IDs were not captured: no mapping of the four extra core skips is
claimed. Actual derived origins were regular App `1.2.16.dev1+ge8b012e38`,
editable Pens 1.0.5 and explicit reviewed Fly source `1505b29`. This dated check
context does not qualify the latest provider cohort or ordinary distribution.

The hook clears Git-local environment variables; manual index-refresh guards
are not assumed to survive it. The successful-push source and Pens raw-index
intervals remain FAILED, writers UNKNOWN; App/Fly/Scriptmix matched. No index was
restored. The author's alternate-index write-tree interval remains NOT
RAW-PRESERVED. The controller retained its incorrect conformance hash label
and independently reviewed report-only correction. Matching 1,084 canonical
tracked identities and 29 first-party reference endpoints are bounded snapshot
results, not transient, untracked or global preservation proof.

This round updates only PLAN, TODO, WORK and cumulative CHANGELOG after the
accepted delivery. The complete prior WORK is archived byte-exact in the private
external task packet, SHA256 `194ff85a416b97a4426291e12c5b04fb11919226c5d04838a6e023f936511aca`.
Fresh checks and independent review of this ledger remain controller gates;
no new release, ordinary installation, root installation or native result follows.

All other TODO rows remain open. Root install.sh remains required and unrun in
this task. All seventeen native rows, full GUI/theme/typing/filter/history and
save/reopen checks, the native fence, provider and graph limits, Issue 123 pause,
private Pages holds, excluded repositories, Book restriction and stopped cleanup
remain unchanged. Continue those authorized tasks through their separate gates.
