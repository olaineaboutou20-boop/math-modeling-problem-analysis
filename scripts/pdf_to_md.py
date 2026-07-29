"""把数模赛题 PDF 转成 Markdown 文本（只提文字，不处理图片）。

用法: python pdf_to_md.py <题目.pdf> [输出.md]
输出默认写到 PDF 同目录、同名 .md。
依赖: pypdf（没有则自动尝试 PyPDF2），可用 pip install pypdf 安装。
"""
import sys
from pathlib import Path


def extract(pdf_path: Path) -> str:
    try:
        from pypdf import PdfReader
    except ImportError:
        from PyPDF2 import PdfReader
    reader = PdfReader(str(pdf_path))
    parts = []
    for i, page in enumerate(reader.pages, 1):
        text = page.extract_text() or ""
        parts.append(f"<!-- 第 {i} 页 -->\n\n{text.strip()}")
    return "\n\n".join(parts)


def main():
    if len(sys.argv) < 2:
        sys.exit("用法: python pdf_to_md.py <题目.pdf> [输出.md]")
    pdf_path = Path(sys.argv[1])
    out_path = Path(sys.argv[2]) if len(sys.argv) > 2 else pdf_path.with_suffix(".md")
    text = extract(pdf_path)
    out_path.write_text(f"# {pdf_path.stem}\n\n{text}\n", encoding="utf-8")
    print(f"已生成 {out_path}（{len(text)} 字符）")


if __name__ == "__main__":
    main()
