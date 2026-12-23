---
this_file: src_docs/md/current/font-ui-lab/batch-ufo-recipe-workbench.md
tags: ["Font UI Lab"]
categories: ["Font UI Lab"]
---

# Batch UFO Recipe Workbench

Build an affine recipe and apply it to explicitly selected UFO directories.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28 with Fontport (fontlab-fontport).
Use a separate Python 3.11+ with fontlab-fontport for the worker.

What: The real transform controls provide six matrix numbers, an exact intensity
percentage, Enabled and Reset transform. There is no current-font capture or
geometry preview: the editor intentionally reports No font supplied. The batch
panel shows the actual per-file log, progress and status from its external worker.

Use: Select source UFO directories and an output directory. Configure an external
Python 3.11 or newer with Fontport through FONTLABAPP_BATCH_PYTHON before starting.
The shared show(parent=None, python=None) API also accepts an explicit interpreter.
Click Start to write `<source-name>-transformed.ufo` outputs. Editing controls or
opening this window does not start a batch. Invalid recipes and paths refuse Start.

Safety: Existing outputs are never overwritten, and outputs inside any selected
source UFO are refused, including filesystem aliases. Source files are read when
each job runs; do not edit them concurrently. Cancel takes effect between files,
so a current job may finish and completed outputs remain. A file failure can be
followed by successful files. A success row reports transform/save completion,
not independent reopened-font validation. Native-only hints and host editing
history are outside this directory-UFO transformation. Closing fences the UI and
hands an active process to the existing supervisor; handoff is not instant exit.

Run **Font UI Lab > Batch UFO Recipe Workbench** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `cddbd50fc499c3c87d25e037e85c864a17f1f4cea088fd26b2d0b0a884fa68f4`

[Python source at `382ce0046e4c`](https://github.com/fontlabcom/fontlab-python-examples/blob/382ce0046e4cf9dc843bbb77947bb07235ac60aa/Scripts/Font%20UI%20Lab/Batch%20UFO%20Recipe%20Workbench.py)
