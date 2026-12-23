---
this_file: src_docs/md/retained-catalogue/categories/layouts.md
---

# Examples: layouts

!!! note "Retained catalogue"

```
This page comes from the retained catalogue. Its launch instructions and native
results describe the earlier tree, archived externally with historical prefix `rescued/part2`, rather than the current
launcher. The documentation build does not rerun these examples.
```

3 records: 3 implemented, 0 blocked.

| Example                                         | Implementation | Native | Licence    |
| ----------------------------------------------- | -------------- | ------ | ---------- |
| [Official basiclayouts](#official-basiclayouts) | implemented    | passed | Apache-2.0 |
| [Official borderlayout](#official-borderlayout) | implemented    | passed | Apache-2.0 |
| [Official flowlayout](#official-flowlayout)     | implemented    | passed | Apache-2.0 |

### Official basiclayouts

- Source: [pyqt/examples / src/pyqt-official/layouts/basiclayouts.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/layouts/basiclayouts.py)
- Port: [`ports/layouts/pyqt-official/basiclayouts-2f94fe07de765888.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/layouts/pyqt-official/basiclayouts-2f94fe07de765888.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run01.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("2f94fe07de765888")  # inside FontLab
examples.close("2f94fe07de765888")
```

### Official borderlayout

- Source: [pyqt/examples / src/pyqt-official/layouts/borderlayout.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/layouts/borderlayout.py)
- Port: [`ports/layouts/pyqt-official/borderlayout-f48955d43ed6196c.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/layouts/pyqt-official/borderlayout-f48955d43ed6196c.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run01.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("f48955d43ed6196c")  # inside FontLab
examples.close("f48955d43ed6196c")
```

### Official flowlayout

- Source: [pyqt/examples / src/pyqt-official/layouts/flowlayout.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/layouts/flowlayout.py)
- Port: [`ports/layouts/pyqt-official/flowlayout-675c9f79650d7507.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/layouts/pyqt-official/flowlayout-675c9f79650d7507.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run01.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("675c9f79650d7507")  # inside FontLab
examples.close("675c9f79650d7507")
```
