"""重排序模块。

实现基于余弦相似度的重排序：对检索结果按 query 与文档内容的相似度降序排列。
"""

import math

from langchain_core.documents import Document


def cosine_similarity(vec_a: list[float], vec_b: list[float]) -> float:
    """计算两向量的余弦相似度。"""
    dot = sum(a * b for a, b in zip(vec_a, vec_b, strict=True))
    norm_a = math.sqrt(sum(a * a for a in vec_a))
    norm_b = math.sqrt(sum(b * b for b in vec_b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


class ScoreReranker:
    """基于余弦相似度对文档列表重排序。"""

    def __init__(self, embeddings):
        """初始化嵌入模型（用于计算 query 与文档的向量）。"""
        self.embeddings = embeddings

    def rerank(
        self, query: str, documents: list[Document], top_k: int | None = None
    ) -> list[Document]:
        """返回按相关性降序排列的文档（前 top_k 个）。"""
        if not documents:
            return []
        query_vec = self.embeddings.embed_query(query)
        scored: list[tuple[float, Document]] = []
        for doc in documents:
            doc_vec = self.embeddings.embed_query(doc.page_content)
            scored.append((cosine_similarity(query_vec, doc_vec), doc))
        scored.sort(key=lambda item: item[0], reverse=True)
        if top_k is not None:
            scored = scored[:top_k]
        return [doc for _, doc in scored]
