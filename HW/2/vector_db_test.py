#!/usr/bin/env python3
"""第二次作业：向量数据库（FAISS）测试。

使用 FAISS 向量数据库（通过 langchain_community.vectorstores.FAISS）：
    - 建库：把 load_docs.py 加载的所有文档转成文本，写入 FAISS
    - 查询：用问题做相似度检索，返回 top-k 文档
    - 删除：删除全部文档，验证删除能力

输出：results/vector_db_report.txt
"""

from pathlib import Path

from langchain_community.vectorstores import FAISS

from embedding_test import get_embeddings
from load_docs import load_all

BASE = Path(__file__).resolve().parent
REPORT_PATH = BASE / "results" / "vector_db_report.txt"


def flatten_docs():
    """加载全部文档并展平"""
    data = load_all()
    docs = []
    for name in data:
        docs.extend(data[name])
    return docs


def main():
    print("=" * 60)
    print("第二次作业：向量数据库（FAISS）测试")
    print("=" * 60)
    docs = flatten_docs()
    texts = [doc.page_content for doc in docs]
    embeddings, backend = get_embeddings()
    lines = []
    lines.append(f"向量数据库后端: {backend}")
    lines.append(f"建库文档数: {len(texts)}")
    # 建库（用 from_documents，保留 source/page 等 metadata）
    ids = [f"doc_{i}" for i in range(len(texts))]
    vectorstore = FAISS.from_documents(docs, embeddings, ids=ids)
    lines.append(f"建库完成: FAISS, 向量数={vectorstore.index.ntotal}")
    # 向量维度
    probe = (
        embeddings.embed_query(texts[0]) if hasattr(embeddings, "embed_query") else None
    )
    if probe is not None:
        lines.append(f"向量维度: {len(probe)}")
    # 查询
    query = "国家教育考试违规处理办法"
    results = vectorstore.similarity_search(query, k=3)
    lines.append(f"查询: {query} -> 返回 {len(results)} 个文档")
    for idx, doc in enumerate(results[:3]):
        preview = doc.page_content[:50].replace("\n", " | ")
        lines.append(
            f"  结果[{idx}]: source={doc.metadata.get('source', '?')} 内容开头: {preview}"
        )
    # 删除
    vectorstore.delete(ids=ids)
    remaining = vectorstore.index.ntotal
    lines.append(f"删除全部后: 剩余向量数={remaining}")
    content = "\n".join(lines) + "\n"
    try:
        REPORT_PATH.parent.mkdir(exist_ok=True)
        with open(REPORT_PATH, "w", encoding="utf-8") as handle:
            handle.write(content)
    except OSError:
        print(f"写文件失败: {REPORT_PATH}")
    print(content)
    print(f"报告已保存: {REPORT_PATH}")


if __name__ == "__main__":
    main()
