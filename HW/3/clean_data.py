#!/usr/bin/env python3
"""数据清洗入口。

读取 data/ 下的原始爬取页面，执行清洗，并输出 results/01_cleaning.txt。
"""

from rag3 import cleaners, report


def build_lines() -> list[str]:
    """构建清洗报告内容。"""
    pages = cleaners.load_raw_pages()
    docs = cleaners.clean_pages(pages)
    total_raw_chars = sum(len(page.text) for page in pages)
    total_clean_chars = sum(len(doc.text) for doc in docs)
    total_dropped = sum(cleaners.count_dropped_lines(page.text) for page in pages)
    lines = [
        "第三次作业：数据清洗",
        "=" * 60,
        f"源文件数: {len(pages)}",
        f"清洗后文档数: {len(docs)}",
        f"总字符数(原始): {total_raw_chars}",
        f"总字符数(清洗后): {total_clean_chars}",
        f"删除的行数: {total_dropped}",
        "知识库来源: https://zs.xmu.edu.cn",
        "=" * 60,
        "清洗规则: 丢弃 URL/标题/爬取时间 头、分隔线、分页导航 junk",
    ]
    return lines


def main() -> None:
    lines = build_lines()
    path = report.write_report("01_cleaning.txt", lines)
    print(f"已写入: {path}")


if __name__ == "__main__":
    main()
