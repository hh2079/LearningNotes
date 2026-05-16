import markdown
from pygments.formatters import HtmlFormatter


def markdown_to_html(md_text):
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

    template = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>
body {{ font-family: 'Microsoft YaHei', sans-serif; font-size: 15px; line-height: 1.8; color: #1e293b; padding: 20px; }}
h1 {{ font-size: 24px; border-bottom: 2px solid #e2e8f0; padding-bottom: 8px; }}
h2 {{ font-size: 20px; margin-top: 24px; }}
h3 {{ font-size: 17px; }}
code {{ background: #f1f5f9; padding: 2px 6px; border-radius: 4px; font-size: 14px; }}
pre {{ background: #f8fafc; padding: 14px; border-radius: 8px; border: 1px solid #e2e8f0; overflow-x: auto; }}
blockquote {{ border-left: 4px solid #3b82f6; padding-left: 14px; color: #64748b; margin-left: 0; }}
a {{ color: #3b82f6; }}
{pygments_css}
</style></head>
<body>{html}</body></html>"""

    return template
