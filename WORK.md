---
this_file: WORK.md
---

## 2026-11-24 — Current checkout

The v1.2.12 GitHub release contains the Issue 271 installer update. Documentation CI passed on `66cc665`. Native installer checks on macOS and Windows remain open.

The merged checkout passed 471 core and 204 Lessons tests together on arm64 Python 3.11, with 83.64% Lessons coverage and 18 Qt deprecation warnings. The separate Lessons coverage check at `66cc665` ran all 204 cases and reached 57.34% against its 80% gate.

The build pins fly-january 0.2.1. At `49d8cd3`, the committed site still has the same Git tree as the 0.1.1 build at `dc46782`. The last strict build stopped at the stylesheet hash check. The docs suite reported 47 passes and 13 failures against the retained inventory. Browser verification is open.

[TODO.md](TODO.md) lists the remaining integration, native and site checks. [lessons/TODO.md](lessons/TODO.md) tracks the packaged Lessons checks.
