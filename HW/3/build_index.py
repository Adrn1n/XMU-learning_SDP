#!/usr/bin/env python3
"""向量库构建入口。

构建 FAISS 向量库，并对配置中的示例问题做检索，输出 results/04_vectorstore.txt。
"""

from rag3 import chunkers, cleaners, config, embedders, report, vectorstores


def build_lines() -> list[str]:
    """构建向量库报告内容。"""
    cleaned_docs = cleaners.clean_all()
    docs = chunkers.to_documents(cleaned_docs)
    chunks = chunkers.split_documents(docs)
    texts = [chunk.page_content for chunk in chunks]
    embeddings, backend = embedders.get_embeddings()
    ids = [f"chunk_{i}" for i in range(len(texts))]
    metadatas = [
        {"source": chunk.metadata.get("source", "?"), "chunk": idx}
        for idx, chunk in enumerate(chunks)
    ]
    vectorstore = vectorstores.build_vectorstore(
        texts, embeddings, ids=ids, metadatas=metadatas
    )
    retriever = vectorstores.make_retriever(vectorstore)
    lines = [
        "第三次作业：向量数据库（FAISS）",
        "=" * 60,
        f"chunk 数: {len(chunks)}",
        f"后端: {backend}",
        "向量库类型: FAISS",
        "=" * 60,
        "示例问题检索结果:",
    ]
    for query in config.BASE_RAG_TEST_QUERIES[:2]:
        docs = vectorstores.retrieve_docs(query, retriever)
        lines.append(f"查询: {query}")
        for doc in docs:
            lines.append(f"  - [{doc.metadata.get('source')}] {doc.page_content[:50]}")
    return lines


def main() -> None:
    lines = build_lines()
    path = report.write_report("04_vectorstore.txt", lines)
    print(f"已写入: {path}")


if __name__ == "__main__":
    main()
