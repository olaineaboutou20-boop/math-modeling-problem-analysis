"""把数模数据附件 xlsx 转成 LLM 易读的 Markdown 概览，并把全量数据导出为 CSV。

用法: python xlsx_to_md.py <数据.xlsx> [输出.md] [预览行数]
- 输出默认写到 xlsx 同目录、同名 .md
- 每个 sheet 的全量数据导出到 <同名>_data/<sheet名>.csv，供后续建模代码直接读取
- 预览行数默认 15

依赖: openpyxl（pip install openpyxl）
"""
import csv
import sys
from pathlib import Path

from openpyxl import load_workbook


def cell_str(v) -> str:
    if v is None:
        return ""
    s = str(v)
    return s.replace("|", "\\|").replace("\n", " ")


def md_table(rows: list[list[str]]) -> str:
    if not rows:
        return "（空表）"
    header, body = rows[0], rows[1:]
    width = len(header)
    lines = [
        "| " + " | ".join(header) + " |",
        "|" + "---|" * width,
    ]
    lines += ["| " + " | ".join(r + [""] * (width - len(r))) + " |" for r in body]
    return "\n".join(lines)


def main():
    if len(sys.argv) < 2:
        sys.exit("用法: python xlsx_to_md.py <数据.xlsx> [输出.md] [预览行数]")
    xlsx_path = Path(sys.argv[1])
    out_path = Path(sys.argv[2]) if len(sys.argv) > 2 else xlsx_path.with_suffix(".md")
    n_preview = int(sys.argv[3]) if len(sys.argv) > 3 else 15

    wb = load_workbook(str(xlsx_path), read_only=True, data_only=True)
    data_dir = xlsx_path.parent / f"{xlsx_path.stem}_data"
    data_dir.mkdir(exist_ok=True)

    doc = [f"# {xlsx_path.name} 数据概览\n"]
    doc.append(f"共 {len(wb.sheetnames)} 个 sheet：{', '.join(wb.sheetnames)}\n")

    for name in wb.sheetnames:
        ws = wb[name]
        rows = [[cell_str(c) for c in row] for row in ws.iter_rows(values_only=True)]
        n_rows, n_cols = len(rows), max((len(r) for r in rows), default=0)

        doc.append(f"\n## Sheet: {name}\n")
        doc.append(f"- 规模：{n_rows} 行 × {n_cols} 列")
        if rows:
            doc.append(f"- 列名：{', '.join(rows[0])}")
        doc.append(f"\n### 前 {min(n_preview, n_rows)} 行预览\n")
        doc.append(md_table(rows[: n_preview + 1]))

        csv_path = data_dir / f"{name}.csv"
        with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
            csv.writer(f).writerows(rows)
        doc.append(f"\n\n全量数据已导出：`{csv_path}`")

    out_path.write_text("\n".join(doc) + "\n", encoding="utf-8")
    print(f"已生成 {out_path}；全量数据在 {data_dir}/")


if __name__ == "__main__":
    main()
