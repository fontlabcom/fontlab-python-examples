---
this_file: lessons/WORK.md
---

## 2026-11-24 — Lessons verification

On the merged checkout, 471 core and 204 Lessons tests passed together on arm64 Python 3.11. The run measured 83.64% combined Lessons coverage and reported 18 Qt deprecation warnings. In the 2026-11-19 installer qualification, all 204 standalone Lessons tests passed with 57.34% coverage against the 80% gate (`66cc665`).

The v1.2.6 wheel/sdist and ordinary-install checks cover the package before the Qt and network helpers were added. Current artifact checks, native acceptance of the thirteen packaged GetGo menus, and the four archive inputs remain in [TODO.md](TODO.md).
