---
this_file: src_docs/md/retained-catalogue/categories/widgets.md
---

# Examples: widgets

!!! note "Retained catalogue"

```
This page comes from the retained catalogue. Its launch instructions and native
results describe the earlier tree, archived externally with historical prefix `rescued/part2`, rather than the current
launcher. The documentation build does not rerun these examples.
```

21 records: 20 implemented, 1 blocked.

| Example                                             | Implementation | Native  | Licence      |
| --------------------------------------------------- | -------------- | ------- | ------------ |
| [Official calculator](#official-calculator)         | implemented    | passed  | Apache-2.0   |
| [Official calendarwidget](#official-calendarwidget) | implemented    | passed  | Apache-2.0   |
| [Official digitalclock](#official-digitalclock)     | implemented    | passed  | Apache-2.0   |
| [Official groupbox](#official-groupbox)             | implemented    | passed  | Apache-2.0   |
| [Official icons](#official-icons)                   | implemented    | passed  | Apache-2.0   |
| [Official lineedits](#official-lineedits)           | implemented    | passed  | Apache-2.0   |
| [Official movie](#official-movie)                   | implemented    | passed  | Apache-2.0   |
| [Official sliders](#official-sliders)               | implemented    | passed  | Apache-2.0   |
| [Official spinboxes](#official-spinboxes)           | implemented    | passed  | Apache-2.0   |
| [Official styles](#official-styles)                 | implemented    | passed  | Apache-2.0   |
| [Official windowflags](#official-windowflags)       | implemented    | passed  | Apache-2.0   |
| [PyQt Widgets](#pyqt-widgets)                       | implemented    | passed  | BSD-3-Clause |
| [PyQt6 exe](#pyqt6-exe)                             | blocked        | not run | MIT          |
| [QAbstractTableModel](#qabstracttablemodel)         | implemented    | passed  | MIT          |
| [QLabel](#qlabel)                                   | implemented    | passed  | MIT          |
| [QListView](#qlistview)                             | implemented    | passed  | MIT          |
| [Qt dark theme](#qt-dark-theme)                     | implemented    | passed  | MIT          |
| [Qt Text Editor](#qt-text-editor)                   | implemented    | passed  | MIT          |
| [QTreeView](#qtreeview)                             | implemented    | passed  | MIT          |
| [QVBoxLayout](#qvboxlayout)                         | implemented    | passed  | MIT          |
| [Signals and Slots](#signals-and-slots)             | implemented    | passed  | MIT          |

### Official calculator

- Source: [pyqt/examples / src/pyqt-official/widgets/calculator.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/widgets/calculator.py)
- Port: [`ports/widgets/pyqt-official/calculator-356e4e807f1e789f.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-official/calculator-356e4e807f1e789f.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run02.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("356e4e807f1e789f")  # inside FontLab
examples.close("356e4e807f1e789f")
```

### Official calendarwidget

- Source: [pyqt/examples / src/pyqt-official/widgets/calendarwidget.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/widgets/calendarwidget.py)
- Port: [`ports/widgets/pyqt-official/calendarwidget-b91effc45f81fbb0.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-official/calendarwidget-b91effc45f81fbb0.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run02.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("b91effc45f81fbb0")  # inside FontLab
examples.close("b91effc45f81fbb0")
```

### Official digitalclock

- Source: [pyqt/examples / src/pyqt-official/widgets/digitalclock.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/widgets/digitalclock.py)
- Port: [`ports/widgets/pyqt-official/digitalclock-3040b9f6b267a196.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-official/digitalclock-3040b9f6b267a196.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run02.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("3040b9f6b267a196")  # inside FontLab
examples.close("3040b9f6b267a196")
```

### Official groupbox

- Source: [pyqt/examples / src/pyqt-official/widgets/groupbox.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/widgets/groupbox.py)
- Port: [`ports/widgets/pyqt-official/groupbox-f702b62aa47629ad.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-official/groupbox-f702b62aa47629ad.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run02.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("f702b62aa47629ad")  # inside FontLab
examples.close("f702b62aa47629ad")
```

### Official icons

- Source: [pyqt/examples / src/pyqt-official/widgets/icons/icons.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/widgets/icons/icons.py)
- Port: [`ports/widgets/pyqt-official/icons-505d60a757bbc177.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-official/icons-505d60a757bbc177.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run01.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("505d60a757bbc177")  # inside FontLab
examples.close("505d60a757bbc177")
```

### Official lineedits

- Source: [pyqt/examples / src/pyqt-official/widgets/lineedits.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/widgets/lineedits.py)
- Port: [`ports/widgets/pyqt-official/lineedits-84cb59e07adfae2c.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-official/lineedits-84cb59e07adfae2c.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run02.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("84cb59e07adfae2c")  # inside FontLab
examples.close("84cb59e07adfae2c")
```

### Official movie

- Source: [pyqt/examples / src/pyqt-official/widgets/movie/movie.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/widgets/movie/movie.py)
- Port: [`ports/widgets/pyqt-official/movie-a3b3cbe51c1506c6.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-official/movie-a3b3cbe51c1506c6.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run01.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("a3b3cbe51c1506c6")  # inside FontLab
examples.close("a3b3cbe51c1506c6")
```

### Official sliders

- Source: [pyqt/examples / src/pyqt-official/widgets/sliders.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/widgets/sliders.py)
- Port: [`ports/widgets/pyqt-official/sliders-36805750b888fba6.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-official/sliders-36805750b888fba6.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run03.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("36805750b888fba6")  # inside FontLab
examples.close("36805750b888fba6")
```

### Official spinboxes

- Source: [pyqt/examples / src/pyqt-official/widgets/spinboxes.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/widgets/spinboxes.py)
- Port: [`ports/widgets/pyqt-official/spinboxes-468179092748a72e.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-official/spinboxes-468179092748a72e.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run03.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("468179092748a72e")  # inside FontLab
examples.close("468179092748a72e")
```

### Official styles

- Source: [pyqt/examples / src/pyqt-official/widgets/styles.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/widgets/styles.py)
- Port: [`ports/widgets/pyqt-official/styles-9e21c6536fda7a23.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-official/styles-9e21c6536fda7a23.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run03.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("9e21c6536fda7a23")  # inside FontLab
examples.close("9e21c6536fda7a23")
```

### Official windowflags

- Source: [pyqt/examples / src/pyqt-official/widgets/windowflags.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/pyqt-official/widgets/windowflags.py)
- Port: [`ports/widgets/pyqt-official/windowflags-136c45cc9f97c218.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-official/windowflags-136c45cc9f97c218.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `f358589`; workspace evidence `examples-cleanroom/review/run03.jsonl`)
- Licence: Apache-2.0

```python
import fontlab_python_examples as examples

handle = examples.launch("136c45cc9f97c218")  # inside FontLab
examples.close("136c45cc9f97c218")
```

### PyQt Widgets

- Source: [pyqt/examples / src/02 PyQt Widgets/main.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/02%20PyQt%20Widgets/main.py)
- Port: [`ports/widgets/pyqt-examples/main-2d8e8e07a6469499.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-examples/main-2d8e8e07a6469499.py)
- Implementation: **implemented**
- Native acceptance: passed (historical record; workspace evidence `tg4-second-batch/native-PyQt_Widgets.json`)
- Licence: BSD-3-Clause

```python
import fontlab_python_examples as examples

handle = examples.launch("2d8e8e07a6469499")  # inside FontLab
examples.close("2d8e8e07a6469499")
```

### PyQt6 exe

- Source: [pyqt/examples / src/08 PyQt6 exe/src/main/python/main.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/08%20PyQt6%20exe/src/main/python/main.py)
- Port: `ports/widgets/pyqt-examples/main-d69bb62e126a51e9.py` (blocked; this file was never written)
- Implementation: **blocked**
- Native acceptance: not run (blocked)
- Licence: MIT
- Blocked: fbs ApplicationContext requires a standalone PyQt6 QApplication and freezer runtime; FontLab exposes only its existing embedded PythonQt application.

### QAbstractTableModel

- Source: [pyqt/examples / src/14 QAbstractTableModel example/main.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/14%20QAbstractTableModel%20example/main.py)
- Port: [`ports/widgets/pyqt-examples/main-31fc7691c18d55f2.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-examples/main-31fc7691c18d55f2.py)
- Implementation: **implemented**
- Native acceptance: passed (historical record; workspace evidence `tg4-second-batch/native-QAbstractTableModel.json`)
- Licence: MIT

```python
import fontlab_python_examples as examples

handle = examples.launch("31fc7691c18d55f2")  # inside FontLab
examples.close("31fc7691c18d55f2")
```

### QLabel

- Source: [pyqt/examples / src/01 PyQt QLabel/main.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/01%20PyQt%20QLabel/main.py)
- Port: [`ports/widgets/pyqt-examples/main-ce3e17a7a2a03a02.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-examples/main-ce3e17a7a2a03a02.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `701df4d`; workspace evidence `verification/first-native-batch.json`)
- Licence: MIT

```python
import fontlab_python_examples as examples

handle = examples.launch("ce3e17a7a2a03a02")  # inside FontLab
examples.close("ce3e17a7a2a03a02")
```

### QListView

- Source: [pyqt/examples / src/13 PyQt6 QListView/main.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/13%20PyQt6%20QListView/main.py)
- Port: [`ports/widgets/pyqt-examples/main-1bf0ade33cd6bf12.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-examples/main-1bf0ade33cd6bf12.py)
- Implementation: **implemented**
- Native acceptance: passed (historical record; workspace evidence `tg4-second-batch/native-QListView.json`)
- Licence: MIT

```python
import fontlab_python_examples as examples

handle = examples.launch("1bf0ade33cd6bf12")  # inside FontLab
examples.close("1bf0ade33cd6bf12")
```

### Qt dark theme

- Source: [pyqt/examples / src/09 Qt dark theme/main.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/09%20Qt%20dark%20theme/main.py)
- Port: [`ports/widgets/pyqt-examples/main-a33bb8c2dce4e115.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-examples/main-a33bb8c2dce4e115.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `b9ead3f`; workspace evidence `examples-resources/acceptance02.jsonl`)
- Licence: MIT

```python
import fontlab_python_examples as examples

handle = examples.launch("a33bb8c2dce4e115")  # inside FontLab
examples.close("a33bb8c2dce4e115")
```

### Qt Text Editor

- Source: [pyqt/examples / src/07 Qt Text Editor/main.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/07%20Qt%20Text%20Editor/main.py)
- Port: [`ports/widgets/pyqt-examples/main-a601a41dc5a3c23a.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-examples/main-a601a41dc5a3c23a.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `b9ead3f`; workspace evidence `examples-resources/acceptance02.jsonl`)
- Licence: MIT

```python
import fontlab_python_examples as examples

handle = examples.launch("a601a41dc5a3c23a")  # inside FontLab
examples.close("a601a41dc5a3c23a")
```

### QTreeView

- Source: [pyqt/examples / src/12 QTreeView example in Python/main.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/12%20QTreeView%20example%20in%20Python/main.py)
- Port: [`ports/widgets/pyqt-examples/main-f5bf995791f1e87b.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-examples/main-f5bf995791f1e87b.py)
- Implementation: **implemented**
- Native acceptance: passed (historical record; workspace evidence `tg4-second-batch/native-QTreeView.json`)
- Licence: MIT

```python
import fontlab_python_examples as examples

handle = examples.launch("f5bf995791f1e87b")  # inside FontLab
examples.close("f5bf995791f1e87b")
```

### QVBoxLayout

- Source: [pyqt/examples / src/03 QVBoxLayout PyQt6/main.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/03%20QVBoxLayout%20PyQt6/main.py)
- Port: [`ports/widgets/pyqt-examples/main-f5ddfd0eaacbf845.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-examples/main-f5ddfd0eaacbf845.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `701df4d`; workspace evidence `verification/first-native-batch.json`)
- Licence: MIT

```python
import fontlab_python_examples as examples

handle = examples.launch("f5ddfd0eaacbf845")  # inside FontLab
examples.close("f5ddfd0eaacbf845")
```

### Signals and Slots

- Source: [pyqt/examples / src/04 PyQt Signals and Slots/main.py](https://github.com/pyqt/examples/blob/83eed0514582c8deb60d9e9e6bff31ceffe4eaeb/src/04%20PyQt%20Signals%20and%20Slots/main.py)
- Port: [`ports/widgets/pyqt-examples/main-79cc15680bc2cebb.py`](https://github.com/fontlabcom/fontlab-python-examples/blob/15243e6bd4f43c057d19dc60ed2d6dfbe612d29d/ports/widgets/pyqt-examples/main-79cc15680bc2cebb.py)
- Implementation: **implemented**
- Native acceptance: passed (commit `701df4d`; workspace evidence `verification/first-native-batch.json`)
- Licence: MIT

```python
import fontlab_python_examples as examples

handle = examples.launch("79cc15680bc2cebb")  # inside FontLab
examples.close("79cc15680bc2cebb")
```
