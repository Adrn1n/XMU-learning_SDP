#!/usr/bin/env python3
"""切片入口。

对清洗后文档执行切分，并输出 results/02_chunking.txt。
"""

from rag3 import chunkers, cleaners, config, report


def build_lines() -> list[str]:
    """构建切分报告内容。"""
    cleaned_docs = cleaners.clean_all()
    docs = chunkers.to_documents(cleaned_docs)
    chunks = chunkers.split_documents(docs)
    sizes = [len(chunk.page_content) for chunk in chunks]
    lines = [
        "第三次作业：切片",
        "=" * 60,
        f"源文档数: {len(docs)}",
        f"切分后 chunk 数: {len(chunks)}",
        f"chunk 大小: min={min(sizes) if sizes else 0}, max={max(sizes) if sizes else 0}, "
        f"avg={sum(sizes) // len(sizes) if sizes else 0}",
        f"chunk_size={config.CHUNK_SIZE}, chunk_overlap={config.CHUNK_OVERLAP}",
        "=" * 60,
        "前 3 个 chunk 预览:",
    ]
    for idx, chunk in enumerate(chunks[:3]):
        preview = chunk.page_content.replace("\n", " | ")[:60]
        lines.append(f"chunk {idx}: {preview}")
    return lines


def main() -> None:
    lines = build_lines()
    path = report.write_report("02_chunking.txt", lines)
    print(f"已写入: {path}")


if __name__ == "__main__":
    main()
