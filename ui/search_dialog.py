from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QLineEdit, QListWidget,
    QListWidgetItem, QLabel,
)
from PyQt6.QtCore import Qt, pyqtSignal


class SearchDialog(QDialog):
    date_clicked = pyqtSignal(str)

    def __init__(self, note_manager, parent=None):
        super().__init__(parent)
        self._nm = note_manager
        self.setWindowTitle("搜索笔记")
        self.setFixedSize(520, 420)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        self._input = QLineEdit()
        self._input.setPlaceholderText("输入关键词搜索所有笔记...")
        self._input.textChanged.connect(self._on_search)
        layout.addWidget(self._input)

        self._result_label = QLabel("输入关键词开始搜索")
        self._result_label.setStyleSheet("color: #94a3b8; font-size: 12px;")
        layout.addWidget(self._result_label)

        self._list = QListWidget()
        self._list.itemDoubleClicked.connect(self._on_item_double_clicked)
        layout.addWidget(self._list)

    def _on_search(self, text):
        self._list.clear()
        if len(text) < 1:
            self._result_label.setText("输入关键词开始搜索")
            return

        results = self._nm.search(text)
        self._result_label.setText(f"找到 {len(results)} 条结果")

        for date_str, line in results:
            item = QListWidgetItem(f"{date_str}  |  {line[:80]}")
            item.setData(Qt.ItemDataRole.UserRole, date_str)
            self._list.addItem(item)

    def _on_item_double_clicked(self, item):
        date_str = item.data(Qt.ItemDataRole.UserRole)
        self.date_clicked.emit(date_str)
        self.accept()
