# SPDX-License-Identifier: Apache-2.0
# Clean-room implementation from clean-room-specs/67170c89593ad35e.md
# this_file: Scripts/Item Views/Fetch More Files.py

"""Show a long folder list in parts of 100 files, as you scroll down.

No font data is changed.
"""

from fontlab_python_lessons import qt_demos as S

import os


@S.fly_layout(
    rows=(("directory",),),
    captions={
        "directory": "Folder",
    },
    help={
        "directory": "The folder to list. Type a path and press Return.",
        "list": "The files of the folder. Scroll to the end to get the next 100.",
        "log": "Which part of the list was read, and when.",
    },
)
def build(qt):
    with S.Session(qt, "Incremental directory listing") as s:
        s.vertical()
        directory = s.line("directory")
        log = s.keep("log", s.g.QPlainTextEdit(s.window))
        log.setReadOnly(True)
        files = []
        shown = [0]
        made = [0]
        c = s.c

        class Listing(c.QAbstractListModel):
            def rowCount(self, parent=None):
                if parent is None:
                    parent = c.QModelIndex()
                return 0 if parent.isValid() else shown[0]

            def data(self, index, role=c.Qt.DisplayRole):
                if not index.isValid() or not 0 <= index.row() < shown[0]:
                    return None
                if role == c.Qt.DisplayRole:
                    return files[index.row()]
                if role == c.Qt.BackgroundRole:
                    if (index.row() // 100) % 2:
                        return None
                    return s.g.QBrush(s.g.QColor(96, 156, 175, 60))
                return None

            def canFetchMore(self, parent):
                return not parent.isValid() and shown[0] < len(files)

            def fetchMore(self, parent):
                if parent.isValid() or shown[0] >= len(files):
                    return
                first = shown[0]
                count = min(100, len(files) - first)
                self.beginInsertRows(c.QModelIndex(), first, first + count - 1)
                shown[0] += count
                self.endInsertRows()
                log.appendPlainText(f"Exposed {first} through {shown[0] - 1}")
                s.state["shown"] = shown[0]

        model = s.keep("model", Listing(s.window))
        s.h.model = model
        s.view("list", model, "QListView")
        s.add(log)
        s.state.update(loading=True, shown=0)

        def enumerate_path(*args):
            try:
                with os.scandir(str(S.value(directory, "text"))) as entries:
                    values = sorted(entry.name for entry in entries)
            except OSError as error:
                s.state["error"] = str(error)
                return
            model.beginResetModel()
            files[:] = values
            shown[0] = 0
            model.endResetModel()
            s.state.update(loading=False, shown=0, total=len(files))
            model.fetchMore(c.QModelIndex())

        def prepare():
            root = s.temp()
            for i in range(made[0], min(205, made[0] + 20)):
                (root / f"entry-{i:03d}.txt").write_text(f"Sample entry {i}\n")
            made[0] = min(205, made[0] + 20)
            if made[0] == 205:
                timer.stop()
                directory.setText(str(root))
                enumerate_path()

        timer = s.timer("prepare_timer", 0, prepare)
        s.link(directory, "returnPressed()", enumerate_path)
        s.keep("prepare", prepare)
        s.keep("enumerate", enumerate_path)
        return s.h


def main():
    """Open this example through the retained App dialog owner."""
    from fontlab_python_lessons.qt_demos import launch

    return launch(build, "restored_fetchmore-67170c89593ad35e", "Fetch More Files")


if __name__ == "__main__":
    main()
