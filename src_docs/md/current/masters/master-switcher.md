---
this_file: src_docs/md/current/masters/master-switcher.md
tags: ["Masters"]
categories: ["Masters"]
---

# Master Switcher

Choose the font's current master from a compact modeless palette.

Setup: FontLab 9, Python 3.11, Fly and App>=1.2.28.

What it does:
    Run the script with a font open. Click a master button; its axis location appears
    below its name. The current master is checked and bold. Use the first nine button
    shortcuts while the palette has focus. The controls change the package master,
    using FontLab's native setMaster/UpdateAll behavior. Close releases owned signals.
    Reopen the palette after changing the font's masters or their locations.

How it works:
    Use the shared App master-switcher panel with one exclusive button per
    master. Show axis locations and highlight the current master after a
    guarded switch.

Why this design:
    A compact palette keeps master navigation available without repeatedly
    opening a larger font-info view.

How to use:
    Open a font and run Masters > Master Switcher. Click a master or use the
    first nine shortcuts while the palette has focus. Reopen after changing
    the masters list or locations.

Benefit:
    Navigate the family masters with visible current state while keeping
    master definitions unchanged.

Run **Masters > Master Switcher** from FontLab's Scripts menu.

Read [collections](../../collections.md) and [contributing](../../contribute.md) before use.

## Source identity

SHA256: `c37c79c99701818639ec2e3804156429b166e951bbb4e6cefc9589d30273e430`

[Python source at `382ce0046e4c`](https://github.com/fontlabcom/fontlab-python-examples/blob/382ce0046e4cf9dc843bbb77947bb07235ac60aa/Scripts/Masters/Master%20Switcher.py)
