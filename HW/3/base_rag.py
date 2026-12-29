#!/usr/bin/env python3
"""基础 RAG 问答入口。

使用 BASE_RAG_TEST_QUERIES 作为测试提问，输出 results/05_base_rag.txt。
"""

from rag3 import chat_models, config, pipeline, rag, report


def build_lines() -> list[str]:
    """构建基础 RAG 报告内容。"""
    retriever, _, backend = pipeline.build_retriever()
    llm = chat_models.get_llm()
    system = rag.BaseRAG(retriever, llm)
    lines = [
        "第三次作业：基础 RAG（数据清洗/切片/向量化/向量库/问答）",
        "=" * 60,
        f"向量库后端: {backend}",
        "交互规则: 每个问题独立检索一次，系统依据最相关知识片段作答",
        "=" * 60,
    ]
    for query in config.BASE_RAG_TEST_QUERIES:
        answer = system.ask(query)
        lines.append(f"用户: {query}")
        lines.append(f"系统: {answer}")
    return lines


def main() -> None:
    lines = build_lines()
    path = report.write_report("05_base_rag.txt", lines)
    print(f"已写入: {path}")


if __name__ == "__main__":
    main()
