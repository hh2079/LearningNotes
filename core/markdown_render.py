import markdown
from pygments.formatters import HtmlFormatter


def markdown_to_html(md_text, font_size=15):
    html = markdown.markdown(
        md_text,
        extensions=["fenced_code", "codehilite", "tables", "nl2br"],
        extension_configs={
            "codehilite": {
                "css_class": "highlight",
                "use_pygments": True,
            }
        },
    )

    pygments_css = HtmlFormatter(style="default").get_style_defs(".highlight")

    ratio = font_size / 15
    h1_size = 24 * ratio
    h2_size = 20 * ratio
    h3_size = 17 * ratio
    code_size = 14 * ratio

    template = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>
body {{ font-family: 'Microsoft YaHei', sans-serif; font-size: {font_size}px; line-height: 1.8; color: #1e293b; padding: 24px 32px; max-width: 780px; margin: 0 auto; }}
h1 {{ font-size: {h1_size}px; border-bottom: 2px solid #e2e8f0; padding-bottom: 8px; }}
h2 {{ font-size: {h2_size}px; margin-top: 24px; }}
h3 {{ font-size: {h3_size}px; }}
code {{ background: #f1f5f9; padding: 2px 6px; border-radius: 4px; font-size: {code_size}px; }}
pre {{ background: #f8fafc; padding: 14px; border-radius: 8px; border: 1px solid #e2e8f0; overflow-x: auto; }}
blockquote {{ border-left: 4px solid #3b82f6; padding-left: 14px; color: #64748b; margin-left: 0; }}
a {{ color: #3b82f6; }}
{pygments_css}
</style></head>
<body>{html}</body></html>"""

    return template
