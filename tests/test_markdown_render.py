from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.markdown_render import markdown_to_html


def test_heading_rendered():
    html = markdown_to_html("# 标题")
    assert "<h1>" in html
    assert "标题" in html


def test_code_block_with_highlight():
    md = "```python\nprint('hello')\n```"
    html = markdown_to_html(md)
    assert "print" in html
    assert '<code' in html or 'pygments' in html.lower() or 'highlight' in html.lower()


def test_bold_text():
    html = markdown_to_html("**粗体**")
    assert "<strong>" in html or "<b>" in html
    assert "粗体" in html


def test_unordered_list():
    html = markdown_to_html("- item1\n- item2")
    assert "<ul>" in html
    assert "<li>" in html


def test_plain_text_passes_through():
    html = markdown_to_html("普通文本")
    assert "普通文本" in html


def test_inline_code():
    html = markdown_to_html("使用 `print()` 函数")
    assert "<code>" in html
    assert "print()" in html
