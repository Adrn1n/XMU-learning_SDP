"""向量数据库模块（FAISS）。"""

from langchain_community.vectorstores.faiss import FAISS
from langchain_core.documents import Document

from rag3 import config


def build_vectorstore(
    texts: list[str],
    embeddings,
    ids: list[str] | None = None,
    metadatas: list[dict] | None = None,
) -> FAISS:
    """用文本与向量构造 FAISS 向量库。"""
    return FAISS.from_texts(texts, embeddings, metadatas=metadatas, ids=ids)


def make_retriever(vectorstore: FAISS, k: int | None = None):
    """基于向量库构造检索器（k 默认 config.TOP_K）。"""
    return vectorstore.as_retriever(k=k if k is not None else config.TOP_K)


def retrieve_docs(question: str, retriever, k: int | None = None) -> list[Document]:
    """用检索器检索问题，返回最相关的文档列表（前 k 个）。"""
    docs = retriever.invoke(question)
    if k is not None:
        docs = docs[:k]
    return docs
