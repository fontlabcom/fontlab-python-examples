---
this_file: PLAN.md
---

Examples teach how to script FontLab. General UI and native helpers belong in App, fontParts and UFO code in Fontport, Glyphs.app code in Glyport, and tools for daily work in Scriptmix. Single checks are in [TODO.md](TODO.md); the plan for the Lessons package is in [lessons/PLAN.md](lessons/PLAN.md).

## 1. Release and clean installation

Publish App and Scriptmix first. Then install Examples in a clean FontLab 9.2 on macOS and Windows. The new windows have been checked in part, from source, on macOS, in the dark theme.

## 2. Examples in FontLab

Open every script and use its controls. Start with the Labs, the Lessons entries and Font UI Lab, because they use the most App widgets. Then check the examples that need a network, hardware OpenGL or the desktop, and the order and lifetime of windows. Repair shared faults in App or in the lessons helpers, not in single scripts.

## 3. Examples that change fonts

Compare the whole font before and after, over repeated edits, Undo, Redo, saving and reopening. Start with the stem scripts, Copy Layers From Font, zones and the kerning import. The serializer format and the zone and master work reserved by decision D31 stay on hold. Font Info > Zones in FontLab is available.

## 4. Labs and originals

Finish the comparison of the sixteen remaining Lab destinations with their original examples. Keep the hashes and licences of all sources. When corrected VFJ files arrive, update the GetGo hashes and exports. Issue 123 stays paused.

## 5. Documentation and licences

Bring the package inventory of the site in line with its lock file, and finish the review of notices and browser licences.
