---
this_file: DEPENDENCIES.md
---

## Conditional installer requirements

`install.vfpy` requires Instamix 1.0.21 or later.

Only conditional installer requirements use `packaging==26.3` in an external uv-managed Python environment. FontLab itself imports only the standard library; no permanent project dependency was added. An unavailable helper fails before sibling execution.

# Dependencies

The 2026-11-01 priority-message candidate requires App
`qt_dialogs.run_standard_message_box`. App .152 does not contain this helper.
The matching development build is `0.2.26.dev153+g44a0d90da`. Package-index
release and native installation were unverified for that build. No additional runtime dependency is added.

## FontLab menus

| Package or runtime     | Version floor                                                    | Purpose                                                                                    |
| ---------------------- | ---------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| FontLab                | 9, embedded Python 3.11                                          | Runs the menu scripts.                                                                     |
| PythonQt               | Supplied with FontLab                                            | Uses the host widgets and existing application instance.                                   |
| fontlab-fly            | 1.3.0 for the menu installer and Lessons                         | Exposes App through `fly.ap` and canonical Pens through `fly.pens`.                        |
| fontlab-fontlabapp     | 1.2.45 for the menu including Copy Layers From Font, 0.2.26.dev0 for standalone Lessons | Supplies font access, UI ownership, models and edit helpers.                               |
| fontlab-python-lessons | No numeric floor declared by the menus                           | Supplies the sixteen packaged Models, Forms and GetGo entrypoints, form and font fixtures. |
| fonttools              | 4.59, optional Lessons extra                                     | Supplies binary-font export operations.                                                    |

Install these packages in FontLab's embedded Python environment. Use the
`fonttools` extra on `fontlab-python-lessons` for binary export lessons.
TypeRig is not a runtime dependency of the rewritten tools. Fontport is for
fontParts/UFO compatibility; Glyport is for Glyphs.app compatibility.

## Current documentation dependencies

The Python 3.13 build installs `src_docs/requirements.txt` with hashes. The lock
pins fly-january 0.4.0 with remote theme assets, MaterialX 10.1.8 for local
search, ProperDocs 1.6.7, MkDocs 1.6.1 and PyMdown Extensions 11.0.1. Package
notices and generated asset hashes are recorded in
`src_docs/md/assets/current-docs-inventory.json`. The transitive browser licence
review remains open.

## Development and tests

| Package            | Version floor         | Purpose                                                     |
| ------------------ | --------------------- | ----------------------------------------------------------- |
| pytest             | 8 in the root project | Runs runtime and documentation tests in separate processes. |
| playwright         | 1.55                  | Checks browser interactions in documentation tests.         |
| pytest-cov         | Not pinned            | Measures optional Lessons test coverage.                    |
| ruff               | Not pinned            | Checks menu-script style.                                   |
| PySide6            | Not pinned            | Provides Qt and QtStateMachine for offscreen menu tests.    |
| PySide6-Essentials | Not pinned            | Provides Qt for separate offscreen Lessons tests.           |
| hatchling          | 1.27                  | Builds the Lessons distribution.                            |
| hatch-vcs          | 0.4                   | Derives the Lessons package version.                        |

Run development tools outside FontLab. Do not load PySide or PyQt in FontLab or
create a second QApplication. Test source prerequisites and commands are listed
in [README.md](README.md). The inventory tools otherwise use Python's standard
library for parsing, hashes, JSON, XML and file paths.
