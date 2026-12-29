#!/usr/bin/env python3
"""向量化入口。

对切分出的 chunk 文本向量化，并输出 results/03_embedding.txt。
"""

from rag3 import chunkers, cleaners, embedders, report


def build_lines() -> list[str]:
    """构建向量化报告内容。"""
    cleaned_docs = cleaners.clean_all()
    docs = chunkers.to_documents(cleaned_docs)
    chunks = chunkers.split_documents(docs)
    texts = [chunk.page_content for chunk in chunks]
    vectors, backend = embedders.embed_texts(texts)
    # 确定性检查：同一文本重复向量化应得到相同向量
    repeat_vectors, _ = embedders.embed_texts([texts[0]])
    deterministic = repeat_vectors[0] == vectors[0]
    dim = len(vectors[0]) if vectors else 0
    lines = [
        "第三次作业：向量化",
        "=" * 60,
        f"chunk 数: {len(chunks)}",
        f"后端: {backend}",
        f"向量维度: {dim}",
        f"确定性检查(同一文本两次向量化): {'通过' if deterministic else '失败'}",
        "=" * 60,
        "前 3 个向量值:",
    ]
    for idx in range(min(3, len(vectors))):
        values = ", ".join(f"{float(value):.4f}" for value in vectors[idx][:dim])
        lines.append(f"vector {idx}: [{values}]")
    return lines


def main() -> None:
    lines = build_lines()
    path = report.write_report("03_embedding.txt", lines)
    print(f"已写入: {path}")


if __name__ == "__main__":
    main()
