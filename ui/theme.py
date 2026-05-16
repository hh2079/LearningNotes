LIGHT_THEME_QSS = """
/* 主窗口 */
QMainWindow {
    background-color: #f8fafc;
}

/* 顶部导航栏 */
#topBar {
    background-color: #ffffff;
    border-bottom: 1px solid #e2e8f0;
    padding: 8px 16px;
}

#appTitle {
    font-size: 16px;
    font-weight: bold;
    color: #0f172a;
}

#navButton {
    color: #64748b;
    font-size: 13px;
    border: none;
    background: transparent;
    padding: 6px 14px;
    border-bottom: 2px solid transparent;
}

#navButton:hover {
    color: #3b82f6;
}

#navButton[active="true"] {
    color: #3b82f6;
    border-bottom: 2px solid #3b82f6;
}

/* 日期栏 */
#dateBar {
    background-color: #ffffff;
    border-bottom: 1px solid #e2e8f0;
    padding: 6px 16px;
}

#dateLabel {
    font-size: 15px;
    font-weight: 600;
    color: #0f172a;
    padding: 4px 12px;
}

#dateLabel:hover {
    color: #3b82f6;
}

#dateArrow {
    font-size: 16px;
    color: #94a3b8;
    border: none;
    background: transparent;
    padding: 4px 10px;
}

#dateArrow:hover {
    color: #3b82f6;
}

/* 编辑区 */
#editorContainer {
    background-color: #ffffff;
}

QPlainTextEdit {
    background-color: #ffffff;
    color: #1e293b;
    font-family: 'Consolas', 'Microsoft YaHei', monospace;
    font-size: 15px;
    line-height: 1.8;
    border: none;
    padding: 20px;
    selection-background-color: #bfdbfe;
}

QPlainTextEdit:focus {
    border: none;
}

QTextBrowser {
    background-color: #ffffff;
    border: none;
    padding: 10px;
}

/* 状态栏 */
QStatusBar {
    background-color: #ffffff;
    border-top: 1px solid #e2e8f0;
    color: #94a3b8;
    font-size: 12px;
    padding: 4px 16px;
}

/* 弹窗 */
QDialog {
    background-color: #ffffff;
}

QLabel {
    color: #334155;
    font-size: 14px;
}

QLineEdit {
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 8px 12px;
    font-size: 14px;
    color: #1e293b;
}

QLineEdit:focus {
    border-color: #3b82f6;
}

QPushButton {
    background-color: #3b82f6;
    color: #ffffff;
    border: none;
    border-radius: 6px;
    padding: 8px 20px;
    font-size: 14px;
}

QPushButton:hover {
    background-color: #2563eb;
}

QPushButton#secondaryButton {
    background-color: #f1f5f9;
    color: #475569;
}

QPushButton#secondaryButton:hover {
    background-color: #e2e8f0;
}

QCalendarWidget {
    background-color: #ffffff;
}

QCalendarWidget QToolButton {
    color: #334155;
    font-size: 14px;
}

QCalendarWidget QAbstractItemView:enabled {
    color: #334155;
    selection-background-color: #dbeafe;
    selection-color: #1e40af;
}

/* 搜索结果列表 */
QListWidget {
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    font-size: 13px;
}

QListWidget::item {
    padding: 10px 14px;
    border-bottom: 1px solid #f1f5f9;
}

QListWidget::item:hover {
    background-color: #f8fafc;
}

QListWidget::item:selected {
    background-color: #eff6ff;
    color: #1e40af;
}
"""
