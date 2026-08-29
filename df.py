from PyQt5.QtCore import Qt, QTimer
import os
import markdown
import sys
import ctypes
from PyQt5.QtGui import  QTextCharFormat, QFont
from PyQt5.QtWidgets import (QWidget, QMainWindow, QApplication, QMessageBox, QLabel, QAction, QTextEdit,
                             QFileDialog, QColorDialog, QSizePolicy, QTreeWidget, QTreeWidgetItem, QTabWidget,
                             QSplitter,QTextBrowser)


def application():
    app = QApplication(sys.argv)
    window = Window()
    window.show()
    sys.exit(app.exec_())


class Window(QMainWindow):
    def __init__(self):
        super(Window, self).__init__()

        self.resize(1100, 700)
        self.updating_format = False
        self.tree = QTreeWidget()
        self.tree.setHeaderHidden(True)
        self.tree.itemClicked.connect(self.heading)
        self.zoom_level = 0
        self.tabs = QTabWidget()
        self.tabs.setTabsClosable(True)

        self.tabs.tabCloseRequested.connect(self.closetab)
        self.tabs.currentChanged.connect(self.updatestatusbar)
        self.tabs.currentChanged.connect(lambda _: self.updateoutline())
        self.tabs.currentChanged.connect(self.windowtitle)

        self.splitter = QSplitter(Qt.Horizontal)
        self.splitter.addWidget(self.tree)
        self.splitter.addWidget(self.tabs)

        self.splitter.setSizes([220, 880])

        self.setCentralWidget(self.splitter)

        self.createmenu()
        self.createstatusbar()

        self.new_tab()

        self.windowtitle()

        self.darkmode = False
        self.settheme()
        self.theme = QAction("Tема", self)
        self.theme.triggered.connect(self.toggletheme)
        self.menuBar().addAction(self.theme)

    def toggletheme(self):
        self.darkmode = not self.darkmode
        self.settheme()

    def settheme(self):
        if self.darkmode:
            self.setStyleSheet(self.setdarkmode())
            self.enabledarktitlebar(True)
        else:
            self.setStyleSheet(self.setwhitemode())
            self.enabledarktitlebar(False)

    def enabledarktitlebar(self, enabled: bool):
        try:
            hwnd = self.winId().__int__()
            value = ctypes.c_int(1 if enabled else 0)
            ctypes.windll.dwmapi.DwmSetWindowAttribute(hwnd, 20, ctypes.byref(value), ctypes.sizeof(value))
        except:
            pass

    def setdarkmode(self):
        return """
        QMainWindow, QWidget, QFrame {
            background: #121212;
            color: #dcdcdc;
        }

        QSplitter {
            background: #121212;
        }

        QTreeWidget {
            background: #1e1e1e;
            color: #dcdcdc;
            border: none;
            outline: 0;
            padding: 4px;
        }

        QTreeWidget::item {
            padding: 6px;
            border-radius: 6px;
            color: #dcdcdc;
        }

        QTreeWidget::item:hover {
            background: #3a3a3a;
        }

        QTreeWidget::item:selected {
            background: #3a3a3a;
            color: white;
        }

        QTextEdit {
            background: #1e1e1e;
            color: #eaeaea;
            border: 1px solid #2a2a2a;
            border-radius: 10px;
            padding: 8px;
        }

        QAbstractScrollArea {
            background: transparent;
        }

        QTabWidget::pane {
            border: none;
            background: #121212;
        }

        QTabBar {
            background: #121212;
        }

        QTabBar::tab {
            background: #2a2a2a;
            color: #dcdcdc;
            padding: 6px 12px;
            margin: 2px;
            border-radius: 8px;
            min-width: 120px;
        }

        QTabBar::tab:hover {
            background: #333333;
            color: white;
        }

        QTabBar::tab:selected {
            background: #3a3a3a;
            color: white;
        }

        QTabBar::tab:selected:hover {
            background: #444444;
        }

        QTabBar::close-button {
            background: transparent;
        }

        QTabBar::close-button:hover {
            background: #5a5a63;
            border-radius: 6px;
        }

        QMenuBar {
            background: #1e1e1e;
            color: #dcdcdc;
            border-bottom: 1px solid #2a2a2a;
        }

        QMenuBar::item {
            padding: 6px 10px;
        }

        QMenuBar::item:selected {
            background: #2f2f2f;
        }

        QMenu {
            background: #1e1e1e;
            color: #dcdcdc;
            border: 1px solid #2a2a2a;
        }

        QMenu::item:selected {
            background: #333333;
        }

        QStatusBar {
            background: #1e1e1e;
            border-top: 1px solid #2a2a2a;
        }

        QStatusBar QLabel {
            color: #ffffff;
        }

        QSplitter::handle {
            background: #121212;
        }

        QScrollBar:vertical, QScrollBar:horizontal {
            background: #121212;
            border: none;
        }

        QScrollBar::handle {
            background: #2a2a2a;
            border-radius: 4px;
        }

        QScrollBar::handle:hover {
            background: #3a3a3a;
        }
        QMenuBar {
            background: #1e1e1e;
            color: #dcdcdc;
            border-bottom: 1px solid #2a2a2a;
            padding: 5px 0px;
        }

        QMenuBar::item {
            padding: 6px 12px;   
            margin: 0px 2px;     
            border-radius: 6px;
        }

        QMenuBar::item:selected {
            background: #2f2f2f;
        }
        """

    def setwhitemode(self):
        return """
                QMainWindow::centralWidget {
                    border-radius: 10px ;
                }            
                QTabBar::close-button {
                    background: transparent;
                    icon-size: 10px;
                    border: none;
                    width: 14px;
                    height: 14px;
                }
                QTabBar::tab {
                     background: #eaeaea;
                     border-radius: 8px;
                     padding: 6px 10px;
                     margin: 2px;
                     min-width: 120px;
                     max-width: 250px;
                }

                QTabBar::tab:selected {
                    background: white;
                }

                QTabBar::tab:hover {
                    background: #f5f5f5;
                }

                QTabBar::tab:selected:hover {
                    background: white;
                }
                QTabBar::close-button:hover {
                    background: #d9d9d9;
                    border-radius: 7px;
                }
                QMenuBar {
                    background: #f5f5f5;
                    border-bottom: 1px solid #dcdcdc;
                    padding: 5px 0px;
                }

                QTabWidget::pane {
                     border: none;
                }

                QMainWindow::separator {
                    width: 0px;
                    height: 0px;
                    background: transparent;
                }

                QMenuBar::item {
                    padding: 6px 12px;
                    margin: 0px 2px;
                    border-radius: 6px;
                }

                QMenuBar::item:selected {
                    background: #e5e5e5;
                }

                QTextEdit {
                    border: 1px solid #dcdcdc;
                    border-radius: 10px;
                    padding: 8px;
                    background: white;
                }

                QTabWidget::pane {
                    border: none;
                }

                QTreeWidget {
                    border: none;
                    padding: 5px;
                    background: #fafafa;
                    outline: 0;
                }

                QTreeWidget::item {
                    padding: 6px;
                    border-radius: 6px;
                    outline: none;
                 }

                 QTreeWidget::item:selected {
                     background: #dfe8ff;
                     color: black;
                     border: none;
                 }

                 QTreeWidget::item:hover {
                     background: #eeeeee;
                 }

                 QStatusBar {
                     border-top: 1px solid #dcdcdc;
                 }
             """

    def createmenu(self):
        menubar = self.menuBar()

        filemenu = menubar.addMenu("Файл")

        new = QAction("Новый", self)
        new.setShortcut("Ctrl+N")
        new.triggered.connect(self.opennewfile)
        filemenu.addAction(new)

        openfile = QAction("Открыть", self)
        openfile.setShortcut("Ctrl+O")
        openfile.triggered.connect(self.openfile)
        filemenu.addAction(openfile)

        savefile = QAction("Сохранить", self)
        savefile.setShortcut("Ctrl+S")
        savefile.triggered.connect(self.save_file)
        filemenu.addAction(savefile)

        saveasf = QAction("Сохранить как", self)
        saveasf.setShortcut("Ctrl+Shift+S")
        saveasf.triggered.connect(self.saveasfile)
        filemenu.addAction(saveasf)

        filemenu.addSeparator()

        exitaction = QAction("Выход", self)
        exitaction.setShortcut("Ctrl+Q")
        exitaction.triggered.connect(self.close)
        filemenu.addAction(exitaction)

        editmenu = menubar.addMenu("Изменить")

        undoact = QAction("Отменить", self)
        undoact.setShortcut("Ctrl+Z")
        undoact.triggered.connect(lambda: self.current_editor().undo())
        editmenu.addAction(undoact)

        redoact = QAction("Повторить", self)
        redoact.setShortcut("Ctrl+Y")
        redoact.triggered.connect(lambda: self.current_editor().redo())
        editmenu.addAction(redoact)

        editmenu.addSeparator()

        cutact = QAction("Вырезать", self)
        cutact.setShortcut("Ctrl+X")
        cutact.triggered.connect(lambda: self.current_editor().cut())
        editmenu.addAction(cutact)

        copyact = QAction("Копировать", self)
        copyact.setShortcut("Ctrl+C")
        copyact.triggered.connect(lambda: self.current_editor().copy())
        editmenu.addAction(copyact)

        pasteact = QAction("Вставить", self)
        pasteact.setShortcut("Ctrl+V")
        pasteact.triggered.connect(lambda: self.current_editor().paste())
        editmenu.addAction(pasteact)

        selectall = QAction("Выделить всё", self)
        selectall.setShortcut("Ctrl+A")
        selectall.triggered.connect(lambda: self.current_editor().selectAll())
        editmenu.addAction(selectall)

        viewmenu = menubar.addMenu("Просмотр")

        zoomin = QAction("Увеличить", self)
        zoomin.setShortcut("Ctrl++")
        zoomin.triggered.connect(self.zoomin)
        viewmenu.addAction(zoomin)

        zoomout = QAction("Уменьшить", self)
        zoomout.setShortcut("Ctrl+-")
        zoomout.triggered.connect(self.zoomout)
        viewmenu.addAction(zoomout)

        zoomreset = QAction("Сбросить масштаб", self)
        zoomreset.setShortcut("Ctrl+0")
        zoomreset.triggered.connect(self.zoom_reset)
        viewmenu.addAction(zoomreset)

        h1action = QAction("H1", self)
        h1action.triggered.connect(self.makeh1)
        menubar.addAction(h1action)

        boldaction = QAction("B", self)
        boldaction.triggered.connect(self.makebold)
        menubar.addAction(boldaction)

        kursiv = QAction("I", self)
        kursiv.triggered.connect(self.makekursiv)
        menubar.addAction(kursiv)

        underlineact = QAction("U", self)
        underlineact.triggered.connect(self.makeunderline)
        menubar.addAction(underlineact)

        coloract = QAction("A", self)
        coloract.triggered.connect(self.changecolor)
        menubar.addAction(coloract)

    def new_tab(self, title="Без имени", content=""):
        editor = QTextEdit()
        preview = QTextBrowser()

        editor.setAcceptRichText(False)
        editor.setFont(QFont("Segoe UI", 11))

        splitter = QSplitter(Qt.Horizontal)

        splitter.addWidget(editor)
        splitter.addWidget(preview)

        splitter.setSizes([600, 400])

        splitter.editor = editor
        splitter.preview = preview

        self.tabs.addTab(splitter, title)
        self.tabs.setCurrentWidget(splitter)

        editor.file_path = None
        if content:
            editor.setPlainText(content)

        editor.textChanged.connect(self.updateoutline)
        editor.textChanged.connect(lambda: self.update_preview(editor, preview))
        self.update_preview(editor, preview)
        editor.cursorPositionChanged.connect(
            self.updatestatusbar
        )

    def opennewfile(self):
        self.new_tab()

    def openfile(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Открыть файл",
            "",
            "Markdown (*.md);;Все файлы (*.*)"
        )
        if file_path:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            self.new_tab(
                os.path.basename(file_path),
                content
            )
            tab = self.tabs.currentWidget()
            editor = getattr(tab, "editor", None)
            editor.file_path = file_path
            editor.document().setModified(False)
            self.windowtitle()
            self.updateoutline()
            self.showtempmessage(
                f"Открыт: {file_path}"
            )

    def save_file(self):
        tab = self.tabs.currentWidget()
        editor = getattr(tab, "editor", None)
        if editor.file_path:
            with open(editor.file_path, "w", encoding="utf-8") as f:
                f.write(editor.toPlainText())
            editor.document().setModified(False)
            self.windowtitle()
            self.updateoutline()
            self.tabs.setTabText(self.tabs.currentIndex(), os.path.basename(editor.file_path))

            self.windowtitle()
            self.showtempmessage(f"Сохранён: {editor.file_path}")
        else:
            self.saveasfile()

    def closetab(self, index):
        tab = self.tabs.widget(index)
        editor = getattr(tab, "editor", None)
        if editor and editor.document().isModified():
            reply = QMessageBox.question(
                self,
                "Несохранённые изменения",
                "Сохранить изменения?",
                QMessageBox.Yes |
                QMessageBox.No |
                QMessageBox.Cancel
            )
            if reply == QMessageBox.Yes:
                self.tabs.setCurrentIndex(index)
                self.save_file()
            elif reply == QMessageBox.Cancel:
                return
        if self.tabs.count() == 1:
            self.new_tab()
            widget = self.tabs.widget(index)
            widget.deleteLater()
            self.tabs.removeTab(index)
            return

        widget = self.tabs.widget(index)
        widget.deleteLater()
        self.tabs.removeTab(index)

    def saveasfile(self):
        editor = self.current_editor()
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Сохранить файл",
            "",
            "Markdown (*.md);;Все файлы (*.*)"
        )

        if file_path:
            if not file_path.endswith(".md"):
                file_path += ".md"

            editor.file_path = file_path
            self.tabs.setTabText(
                self.tabs.currentIndex(),
                os.path.basename(file_path)
            )
            self.save_file()

    def zoomin(self):
        editor = self.current_editor()
        if editor:
            editor.zoomIn()
            self.zoom_level += 1

    def zoomout(self):
        editor = self.current_editor()
        if editor:
            editor.zoomOut()
            self.zoom_level -= 1

    def zoom_reset(self):
        editor = self.current_editor()
        while self.zoom_level > 0:
            self.current_editor().zoomOut()
            self.zoom_level -= 1

        while self.zoom_level < 0:
            self.current_editor().zoomIn()
            self.zoom_level += 1

    def makeh1(self):
        editor = self.current_editor()
        cursor = editor.textCursor()
        if cursor.hasSelection():
            text=cursor.selectedText()
            cursor.insertText(f"#{text}")

    def makebold(self):
        editor = self.current_editor()
        cursor = editor.textCursor()
        if cursor.hasSelection():
            text = cursor.selectedText()
            cursor.insertText(f"**{text}**")

    def makekursiv(self):
        editor = self.current_editor()
        cursor = editor.textCursor()
        if cursor.hasSelection():
            text = cursor.selectedText()
            cursor.insertText(f"*{text}*")

    def makeunderline(self):
        editor = self.current_editor()
        cursor = editor.textCursor()
        if cursor.hasSelection():
            fmt = QTextCharFormat()
            fmt.setFontUnderline(not editor.fontUnderline())
            cursor.mergeCharFormat(fmt)
        else:
            editor.setFontUnderline(not editor.fontUnderline())

    def changecolor(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.current_editor().setTextColor(color)

    def createstatusbar(self):
        self.poslabel = QLabel("Строка 1, столбец 1")
        self.statusBar().addWidget(self.poslabel)
        self.charlabel = QLabel("0 символов")
        self.statusBar().addWidget(self.charlabel)

        spacer = QWidget()

        spacer.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Preferred
        )
        self.statusBar().addWidget(spacer, 1)
        self.tempmessage = QLabel("Готов")
        self.statusBar().addWidget(self.tempmessage)

    def updatestatusbar(self, *args):
        editor = self.current_editor()
        if not editor:
            return
        cursor = editor.textCursor()
        line = cursor.blockNumber() + 1
        col = cursor.columnNumber() + 1
        self.poslabel.setText(f"Строка {line}, столбец {col}")
        text = editor.toPlainText()
        self.charlabel.setText(f"{len(text)} символов")

    def showtempmessage(self, message):
        self.tempmessage.setText(message)
        QTimer.singleShot(3000, lambda: self.tempmessage.setText("Готов"))

    def updateoutline(self):
        editor = self.current_editor()
        if not editor:
            return
        self.tree.clear()

        text = editor.toPlainText()
        lines = text.splitlines()
        stack = []
        for i, line in enumerate(lines):
            stripped = line.lstrip()
            if not stripped.startswith("#"):
                if not stripped.startswith("##"):
                    if not stripped.startswith("###"):
                        continue

            level = len(stripped) - len(stripped.lstrip("#"))
            title = stripped[level:].strip()
            if not title:
                continue
            item = QTreeWidgetItem([title])
            item.line_number = i
            if not stack:
                self.tree.addTopLevelItem(item)
                stack.append((level, item))
                continue

            while stack and stack[-1][0] >= level:
                stack.pop()
            if stack:
                parent_item = stack[-1][1]
                parent_item.addChild(item)
                parent_item.setExpanded(True)
            else:
                self.tree.addTopLevelItem(item)
            stack.append((level, item))

    def current_editor(self):
        tab = self.tabs.currentWidget()
        if not tab:
            return None
        return getattr(tab, "editor", None)

    def update_preview(self, editor, preview):
        text = editor.toPlainText()
        html = markdown.markdown(
            text,
            extensions=["fenced_code", "tables"]
        )
        preview.setHtml(html)

    def heading(self, item):
        editor = self.current_editor()
        if not editor:
            return
        line = getattr(item, "line_number", None)
        if line is None:
            return
        cursor = editor.textCursor()
        cursor.movePosition(cursor.Start)

        for _ in range(line):
            cursor.movePosition(cursor.Down)
        editor.setTextCursor(cursor)
        editor.setFocus()

    def windowtitle(self, *args):
        tab = self.tabs.currentWidget()
        editor = getattr(tab, "editor", None)
        if editor is None:
            self.setWindowTitle("Без имени")
            return
        if hasattr(editor, "file_path") and editor.file_path:
            self.setWindowTitle(os.path.basename(editor.file_path))
        else:
            self.setWindowTitle("Без имени")

application()

