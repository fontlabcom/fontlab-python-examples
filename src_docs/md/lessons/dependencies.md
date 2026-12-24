---
this_file: src_docs/md/lessons/dependencies.md
---

# Dependencies

Production uses fontlab-fontlabapp for guarded font access, selection and owned
dialog cleanup, and fontlab-fly for the existing alias route. FontLab supplies
PythonQt. No alternate Qt runtime is installed into FontLab.

Hatchling and hatch-vcs build the small distribution and derive versions from
Git. Tests use pytest, coverage.py, offscreen PySide6 and FontTools in an external
environment. PySide6 is a test dependency only. The historical launcher stays
separate and is exercised without copying it into the new distribution.

The package requires App 1.2.45 or later and Fly 1.3.0 or later.
Optional fonttools>=4.59 supplies standard pens and subset export/readback.
All 99 GetGo fixture VFJs and original Apache/CC0/OFL license files are packaged.
