#!/usr/bin/env python3
"""优化 RAG 问答入口（重排序 + 多轮对话）。

对 OPTIMIZED_TURNS 中的问题逐轮对话，输出 results/06_optimized_rag.txt。
"""

from rag3 import config, pipeline, rag, report, rerankers, vectorstores


def build_lines() -> list[str]:
    """构建优化 RAG 报告内容。"""
    retriever, embeddings, backend = pipeline.build_retriever()
    reranker = rerankers.ScoreReranker(embeddings)
    system = rag.OptimizedRAG(retriever, reranker)
    history = None
    lines = [
        "第三次作业：优化 RAG（检索重排序 + 多轮对话）",
        "=" * 60,
        f"向量库后端: {backend}",
        f"重排序: 基于余弦相似度对检索结果降序排列；RERANK_TOP_K={config.RERANK_TOP_K}",
        "交互规则: 多轮对话，历史消息自动带入后续问题",
        "=" * 60,
    ]
    for turn in config.OPTIMIZED_TURNS:
        for query in turn:
            docs_before = vectorstores.retrieve_docs(query, retriever, k=config.TOP_K)
            docs_after = reranker.rerank(query, docs_before, top_k=config.RERANK_TOP_K)
            answer, history = system.ask(query, history)
            lines.append(f"用户: {query}")
            lines.append(f"系统: {answer}")
            lines.append(f"对话历史消息数: {len(history)}")
            lines.append(
                "重排序前: "
                + ", ".join(doc.metadata.get("source", "?") for doc in docs_before)
            )
            lines.append(
                "重排序后: "
                + ", ".join(doc.metadata.get("source", "?") for doc in docs_after)
            )
    return lines


def main() -> None:
    lines = build_lines()
    path = report.write_report("06_optimized_rag.txt", lines)
    print(f"已写入: {path}")


if __name__ == "__main__":
    main()
