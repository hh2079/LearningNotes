from datetime import date, timedelta

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QStackedWidget, QStatusBar, QMessageBox,
)
from PyQt6.QtCore import Qt, QEvent, QPropertyAnimation, QEasingCurve, pyqtProperty
from PyQt6.QtGui import QAction, QKeySequence, QFont

from ui.editor import MarkdownEditor
from ui.preview import MarkdownPreview
from ui.calendar_popup import CalendarPopup
from ui.search_dialog import SearchDialog
from ui.settings_dialog import SettingsDialog
from ui.theme import LIGHT_THEME_QSS
from core.note_manager import NoteManager
from core.config import Config


class SlidingButton(QPushButton):
    """带底部滑线动画的导航按钮"""

    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self._underline_width = 0.0
        self.setObjectName("navButton")
        self.setCheckable(True)
        self._anim = QPropertyAnimation(self, b"underline_width")
        self._anim.setDuration(300)
        self._anim.setEasingCurve(QEasingCurve.Type.InOutCubic)

    def get_underline_width(self):
        return self._underline_width

    def set_underline_width(self, w):
        self._underline_width = w
        self.setStyleSheet(self._build_style())

    underline_width = pyqtProperty(
        float, get_underline_width, set_underline_width
    )

    def animate_in(self):
        self._anim.stop()
        self._anim.setStartValue(0.0)
        self._anim.setEndValue(1.0)
        self._anim.start()
        self.setChecked(True)

    def animate_out(self):
        self._anim.stop()
        self._anim.setStartValue(1.0)
        self._anim.setEndValue(0.0)
        self._anim.start()
        self.setChecked(False)

    def _build_style(self):
        w = self._underline_width
        if w > 0.5:
            color = "#3b82f6"
        else:
            color = f"#64748b"
        return (
            f"QPushButton {{ color: {color}; "
            f"border-bottom: 2px solid rgba(59, 130, 246, {w:.2f}); "
            f"padding: 6px 14px; background: transparent; font-size: 13px; }} "
            f"QPushButton:hover {{ color: #3b82f6; }}"
        )


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("学习笔记")
        self.resize(1100, 720)

        # Core
        self._config = Config()
        self._nm = NoteManager(self._config.get("notes_dir"))
        self._current_date = date.today().strftime("%Y-%m-%d")

        # Zoom state
        self._zoom_level = 0
        self._base_editor_font = 13
        self._base_preview_font = 15
        self._base_content_width = 800

        # UI
        central = QWidget()
        self.setCentralWidget(central)
        self._root_layout = QVBoxLayout(central)
        self._root_layout.setContentsMargins(0, 0, 0, 0)
        self._root_layout.setSpacing(0)

        self._build_top_bar()
        self._build_date_bar()

        # Centered content area
        self._stack = QStackedWidget()
        self._stack.setMaximumWidth(self._base_content_width)
        self._editor = MarkdownEditor()
        self._preview = MarkdownPreview()
        self._stack.addWidget(self._editor)
        self._stack.addWidget(self._preview)

        center_row = QHBoxLayout()
        center_row.setContentsMargins(0, 0, 0, 0)
        center_row.addStretch()
        center_row.addWidget(self._stack, 1)
        center_row.addStretch()
        self._root_layout.addLayout(center_row, 1)

        # Status bar
        self._status = QStatusBar()
        self.setStatusBar(self._status)

        # Shortcuts
        save_action = QAction("Save", self)
        save_action.setShortcut(QKeySequence("Ctrl+S"))
        save_action.triggered.connect(self._save_note)
        self.addAction(save_action)

        search_action = QAction("Search", self)
        search_action.setShortcut(QKeySequence("Ctrl+F"))
        search_action.triggered.connect(self._open_search)
        self.addAction(search_action)

        preview_action = QAction("Preview", self)
        preview_action.setShortcut(QKeySequence("Ctrl+P"))
        preview_action.triggered.connect(self._toggle_preview)
        self.addAction(preview_action)

        # Ctrl+0 reset zoom
        reset_action = QAction("Reset Zoom", self)
        reset_action.setShortcut(QKeySequence("Ctrl+0"))
        reset_action.triggered.connect(self._reset_zoom)
        self.addAction(reset_action)

        # Event filter for Ctrl+wheel zoom on editor and preview
        self._editor.installEventFilter(self)
        self._preview.installEventFilter(self)

        # Load today's note
        self._load_current_note()

    # ── Event filter: unified Ctrl+wheel zoom ──────────────────────

    def eventFilter(self, obj, event):
        if event.type() == QEvent.Type.Wheel:
            if event.modifiers() & Qt.KeyboardModifier.ControlModifier:
                delta = event.angleDelta().y()
                if delta > 0:
                    self._zoom_in()
                else:
                    self._zoom_out()
                return True
        return super().eventFilter(obj, event)

    def _zoom_in(self):
        if self._zoom_level >= 20:
            return
        self._zoom_level += 1
        self._apply_zoom()

    def _zoom_out(self):
        if self._zoom_level <= -8:
            return
        self._zoom_level -= 1
        self._apply_zoom()

    def _reset_zoom(self):
        self._zoom_level = 0
        self._apply_zoom()

    def _apply_zoom(self):
        # Editor font
        editor_font_size = self._base_editor_font + self._zoom_level
        font = self._editor.font()
        font.setPointSize(max(6, editor_font_size))
        self._editor.setFont(font)

        # Content width scales with zoom
        self._stack.setMaximumWidth(
            max(400, self._base_content_width + self._zoom_level * 30)
        )

        # Preview: regenerate HTML with scaled font
        preview_font_size = self._base_preview_font + self._zoom_level
        if self._stack.currentIndex() == 1:
            self._preview.show_markdown(self._editor.get_content(), preview_font_size)

        pct = 100 + int(self._zoom_level / 15 * 100)
        self._status.showMessage(f"缩放: {pct}%", 1500)

    # ── Top bar / Date bar ─────────────────────────────────────────

    def _build_top_bar(self):
        bar = QWidget()
        bar.setObjectName("topBar")
        h = QHBoxLayout(bar)
        h.setContentsMargins(16, 8, 16, 8)

        title = QLabel("📒 学习笔记")
        title.setObjectName("appTitle")
        h.addWidget(title)
        h.addStretch()

        self._btn_search = SlidingButton("搜索")
        self._btn_search.clicked.connect(self._open_search)
        h.addWidget(self._btn_search)

        self._btn_preview = SlidingButton("预览")
        self._btn_preview.clicked.connect(self._toggle_preview)
        h.addWidget(self._btn_preview)

        self._btn_settings = SlidingButton("设置")
        self._btn_settings.clicked.connect(self._open_settings)
        h.addWidget(self._btn_settings)

        self._root_layout.addWidget(bar)

    def _build_date_bar(self):
        bar = QWidget()
        bar.setObjectName("dateBar")
        h = QHBoxLayout(bar)
        h.setContentsMargins(0, 4, 0, 4)
        h.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self._btn_prev = QPushButton("◀")
        self._btn_prev.setObjectName("dateArrow")
        self._btn_prev.clicked.connect(self._go_prev_day)
        h.addWidget(self._btn_prev)

        self._date_label = QLabel(self._format_date_label(self._current_date))
        self._date_label.setObjectName("dateLabel")
        self._date_label.mousePressEvent = lambda e: self._open_calendar()
        h.addWidget(self._date_label)

        self._btn_next = QPushButton("▶")
        self._btn_next.setObjectName("dateArrow")
        self._btn_next.clicked.connect(self._go_next_day)
        h.addWidget(self._btn_next)

        self._root_layout.addWidget(bar)

    def _format_date_label(self, date_str):
        d = date.fromisoformat(date_str)
        weekdays = ["一", "二", "三", "四", "五", "六", "日"]
        wd = weekdays[d.weekday()]
        return f"📅 {date_str}  星期{wd} ▼"

    # ── Note loading / saving ──────────────────────────────────────

    def _load_current_note(self):
        self._nm.create_note(self._current_date)
        content = self._nm.read_note(self._current_date)
        self._editor.set_content(content)
        self._date_label.setText(self._format_date_label(self._current_date))
        self._update_status()

    def _save_note(self):
        content = self._editor.get_content()
        self._nm.save_note(self._current_date, content)
        self._editor.mark_saved()
        self._status.showMessage("已保存", 2000)
        self._update_status()

    def _update_status(self):
        stats = self._nm.get_stats()
        char_count = len(self._editor.get_content())
        filepath = self._nm._filepath(self._current_date)
        self._status.showMessage(
            f"{filepath} | {char_count} 字 | 共 {stats['total_notes']} 篇笔记"
        )

    # ── Toggle edit / preview ──────────────────────────────────────

    def _toggle_preview(self):
        if self._stack.currentIndex() == 0:
            font_size = self._base_preview_font + self._zoom_level
            self._preview.show_markdown(self._editor.get_content(), font_size)
            self._stack.setCurrentIndex(1)
            self._btn_preview.setText("编辑")
            self._btn_preview.animate_in()
        else:
            self._stack.setCurrentIndex(0)
            self._btn_preview.setText("预览")
            self._btn_preview.animate_out()

    # ── Navigation ─────────────────────────────────────────────────

    def _go_prev_day(self):
        self._maybe_save_before_switch()
        d = date.fromisoformat(self._current_date) - timedelta(days=1)
        self._current_date = d.strftime("%Y-%m-%d")
        self._load_current_note()

    def _go_next_day(self):
        self._maybe_save_before_switch()
        d = date.fromisoformat(self._current_date) + timedelta(days=1)
        self._current_date = d.strftime("%Y-%m-%d")
        self._load_current_note()

    def _open_calendar(self):
        self._maybe_save_before_switch()
        popup = CalendarPopup(self._current_date, self)
        popup.date_selected.connect(self._on_date_selected)
        popup.exec()

    def _on_date_selected(self, date_str):
        self._current_date = date_str
        self._load_current_note()

    # ── Search / Settings ──────────────────────────────────────────

    def _open_search(self):
        dlg = SearchDialog(self._nm, self)
        dlg.date_clicked.connect(self._on_search_result_clicked)
        dlg.exec()
        self._btn_search.animate_out()

    def _on_search_result_clicked(self, date_str):
        self._maybe_save_before_switch()
        self._current_date = date_str
        self._load_current_note()

    def _open_settings(self):
        dlg = SettingsDialog(self._config, self)
        if dlg.exec():
            new_dir = self._config.get("notes_dir")
            self._nm = NoteManager(new_dir)
            self._load_current_note()
        self._btn_settings.animate_out()

    # ── Misc ───────────────────────────────────────────────────────

    def _maybe_save_before_switch(self):
        if self._editor.is_modified():
            reply = QMessageBox.question(
                self, "未保存的修改",
                "当前笔记有未保存的修改，是否保存？",
                QMessageBox.StandardButton.Save
                | QMessageBox.StandardButton.Discard
                | QMessageBox.StandardButton.Cancel,
            )
            if reply == QMessageBox.StandardButton.Save:
                self._save_note()
            elif reply == QMessageBox.StandardButton.Cancel:
                return

    def closeEvent(self, event):
        self._maybe_save_before_switch()
        self._config.set("window_width", self.width())
        self._config.set("window_height", self.height())
        self._config.save()
        super().closeEvent(event)
