---
this_file: src_docs/md/retained-catalogue/categories/tools.md
---

# Examples: tools

!!! note "Retained catalogue"

```
This page comes from the retained catalogue. Its launch instructions and native
results describe the earlier tree, archived externally with historical prefix `rescued/part2`, rather than the current
launcher. The documentation build does not rerun these examples.
```

4 records: 4 implemented, 0 blocked.

| Example                                               | Implementation | Native | Licence    |
| ----------------------------------------------------- | -------------- | ------ | ---------- |
| [Official codecs](#official-codecs)                   | implemented    | passed | Apache-2.0 |
| [Official customcompleter](#official-customcompleter) | implemented    | passed | Apache-2.0 |
| [Official i18n](#official-i18n)                       | implemented    | passed | Apache-2.0 |
| [Official regexp](#official-regexp)                   | implemented    | passed | Apache-2.0 |

### Official codecs

- Source: [pyqt/examples / src/pyqt-official/tools/codecs/codecs.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/tools/codecs/codecs.py)
- Port: [`ports/tools/pyqt-official/codecs-19571722ed96aa9c.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/tools/pyqt-official/codecs-19571722ed96aa9c.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run01.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("19571722ed96aa9c")  # inside FontLab
examples.close("19571722ed96aa9c")
```

### Official customcompleter

- Source: [pyqt/examples / src/pyqt-official/tools/customcompleter/customcompleter.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/tools/customcompleter/customcompleter.py)
- Port: [`ports/tools/pyqt-official/customcompleter-10ef4dacb4db4080.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/tools/pyqt-official/customcompleter-10ef4dacb4db4080.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run01.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("10ef4dacb4db4080")  # inside FontLab
examples.close("10ef4dacb4db4080")
```

### Official i18n

- Source: [pyqt/examples / src/pyqt-official/tools/i18n/i18n.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/tools/i18n/i18n.py)
- Port: [`ports/tools/pyqt-official/i18n-eca1cd9ef1528607.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/tools/pyqt-official/i18n-eca1cd9ef1528607.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run01.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("eca1cd9ef1528607")  # inside FontLab
examples.close("eca1cd9ef1528607")
```

### Official regexp

- Source: [pyqt/examples / src/pyqt-official/tools/regexp.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/tools/regexp.py)
- Port: [`ports/tools/pyqt-official/regexp-626fd0acec74fd91.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/tools/pyqt-official/regexp-626fd0acec74fd91.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run01.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("626fd0acec74fd91")  # inside FontLab
examples.close("626fd0acec74fd91")
```
