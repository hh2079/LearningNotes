from PyQt6.QtWidgets import QPlainTextEdit
from PyQt6.QtGui import QFont, QSyntaxHighlighter, QTextCharFormat, QColor, QFontMetrics
from PyQt6.QtCore import QRegularExpression


class MdHighlighter(QSyntaxHighlighter):
    """Markdown 语法高亮"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self._rules = []

        fmt_h1 = QTextCharFormat()
        fmt_h1.setForeground(QColor("#7c3aed"))
        fmt_h1.setFontWeight(700)
        fmt_h1.setFontPointSize(20)
        self._rules.append((QRegularExpression(r"^# .+$"), fmt_h1))

        fmt_h2 = QTextCharFormat()
        fmt_h2.setForeground(QColor("#2563eb"))
        fmt_h2.setFontWeight(600)
        fmt_h2.setFontPointSize(17)
        self._rules.append((QRegularExpression(r"^## .+$"), fmt_h2))

        fmt_h3 = QTextCharFormat()
        fmt_h3.setForeground(QColor("#0891b2"))
        fmt_h3.setFontWeight(600)
        fmt_h3.setFontPointSize(15)
        self._rules.append((QRegularExpression(r"^### .+$"), fmt_h3))

        fmt_bold = QTextCharFormat()
        fmt_bold.setFontWeight(700)
        self._rules.append((QRegularExpression(r"\*\*[^*]+\*\*"), fmt_bold))

        fmt_code = QTextCharFormat()
        fmt_code.setForeground(QColor("#dc2626"))
        fmt_code.setBackground(QColor("#fef2f2"))
        self._rules.append((QRegularExpression(r"`[^`]+`"), fmt_code))

        fmt_fence = QTextCharFormat()
        fmt_fence.setForeground(QColor("#6b7280"))
        self._rules.append((QRegularExpression(r"^```.*$"), fmt_fence))

        fmt_link = QTextCharFormat()
        fmt_link.setForeground(QColor("#3b82f6"))
        self._rules.append((QRegularExpression(r"\[.+?\]\(.+?\)"), fmt_link))

    def highlightBlock(self, text):
        for pattern, fmt in self._rules:
            it = pattern.globalMatch(text)
            while it.hasNext():
                m = it.next()
                self.setFormat(m.capturedStart(), m.capturedLength(), fmt)


class MarkdownEditor(QPlainTextEdit):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFont(QFont("Consolas", 13))
        self.setTabStopDistance(QFontMetrics(self.font()).horizontalAdvance(" ") * 4)
        self._highlighter = MdHighlighter(self.document())
        self._modified = False
        self.textChanged.connect(self._on_text_changed)

    def _on_text_changed(self):
        self._modified = True

    def is_modified(self):
        return self._modified

    def mark_saved(self):
        self._modified = False

    def set_content(self, text):
        self.setPlainText(text)
        self._modified = False

    def get_content(self):
        return self.toPlainText()
