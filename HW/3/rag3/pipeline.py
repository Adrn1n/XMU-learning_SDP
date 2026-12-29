"""流水线构建工具。

提供 build_retriever()：清洗 -> 切分 -> 向量化 -> FAISS 向量库 -> 检索器，
供 base_rag.py / optimized_rag.py 复用。
"""

from typing import Any

from rag3 import chunkers, cleaners, embedders, vectorstores

EmbeddingsLike = Any


def build_retriever() -> tuple[Any, EmbeddingsLike, str]:
    """构建 RAG 检索器；返回 (retriever, embeddings, 后端说明)。"""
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
    return retriever, embeddings, backend
