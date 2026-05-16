from PyQt6.QtWidgets import QTextBrowser
from core.markdown_render import markdown_to_html


class MarkdownPreview(QTextBrowser):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setOpenExternalLinks(True)

    def show_markdown(self, md_text, font_size=15):
        if not md_text.strip():
            self.setHtml("<p style='color:#94a3b8;'>暂无内容</p>")
            return
        html = markdown_to_html(md_text, font_size)
        self.setHtml(html)
