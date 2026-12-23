---
this_file: src_docs/md/retained-catalogue/categories/xmlpatterns.md
---

# Examples: xmlpatterns

!!! note "Retained catalogue"

```
This page comes from the retained catalogue. Its launch instructions and native
results describe the earlier tree, archived externally with historical prefix `rescued/part2`, rather than the current
launcher. The documentation build does not rerun these examples.
```

1 records: 1 implemented, 0 blocked.

| Example                             | Implementation | Native | Licence    |
| ----------------------------------- | -------------- | ------ | ---------- |
| [Official schema](#official-schema) | implemented    | passed | Apache-2.0 |

### Official schema

- Source: [pyqt/examples / src/pyqt-official/xmlpatterns/schema/schema.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/xmlpatterns/schema/schema.py)
- Port: [`ports/xmlpatterns/pyqt-official/schema-1e5d0f7289e1b36e.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/xmlpatterns/pyqt-official/schema-1e5d0f7289e1b36e.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run08.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("1e5d0f7289e1b36e")  # inside FontLab
examples.close("1e5d0f7289e1b36e")
```
