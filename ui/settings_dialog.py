from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QFileDialog, QMessageBox,
)


class SettingsDialog(QDialog):
    def __init__(self, config, parent=None):
        super().__init__(parent)
        self._config = config
        self.setWindowTitle("设置")
        self.setFixedSize(460, 200)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(16)

        path_layout = QHBoxLayout()
        path_layout.addWidget(QLabel("笔记存储路径:"))
        self._path_input = QLineEdit()
        self._path_input.setText(self._config.get("notes_dir"))
        path_layout.addWidget(self._path_input)

        browse_btn = QPushButton("浏览...")
        browse_btn.setObjectName("secondaryButton")
        browse_btn.clicked.connect(self._browse)
        path_layout.addWidget(browse_btn)
        layout.addLayout(path_layout)

        hint = QLabel("修改路径后，已存在的笔记文件不会自动迁移。")
        hint.setStyleSheet("color: #94a3b8; font-size: 12px;")
        layout.addWidget(hint)

        layout.addStretch()

        btn_layout = QHBoxLayout()
        btn_layout.addStretch()

        cancel_btn = QPushButton("取消")
        cancel_btn.setObjectName("secondaryButton")
        cancel_btn.clicked.connect(self.reject)
        btn_layout.addWidget(cancel_btn)

        save_btn = QPushButton("保存")
        save_btn.clicked.connect(self._save)
        btn_layout.addWidget(save_btn)

        layout.addLayout(btn_layout)

    def _browse(self):
        dir_path = QFileDialog.getExistingDirectory(self, "选择笔记存储目录")
        if dir_path:
            self._path_input.setText(dir_path)

    def _save(self):
        new_path = self._path_input.text().strip()
        if not new_path:
            QMessageBox.warning(self, "错误", "路径不能为空")
            return
        self._config.set("notes_dir", new_path)
        self._config.save()
        self.accept()
