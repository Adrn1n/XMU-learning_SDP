"""rerankers 模块单元测试。"""

import unittest

from langchain_core.documents import Document
from rag3 import embedders, rerankers


class TestScoreReranker(unittest.TestCase):
    def setUp(self):
        self.embeddings, _ = embedders.get_embeddings()
        self.reranker = rerankers.ScoreReranker(self.embeddings)

    def test_rerank_reorders_by_relevance(self):
        docs = [
            Document(page_content="关于体育的全部内容", metadata={"source": "sports"}),
            Document(page_content="关于计算机系的全部内容", metadata={"source": "cs"}),
        ]
        # query 与 docs[1] 完全一致时，docs[1] 的相似度最高
        query = "关于计算机系的全部内容"
        result = self.reranker.rerank(query, docs, top_k=2)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0].metadata["source"], "cs")

    def test_rerank_top_k(self):
        docs = [
            Document(page_content=f"内容 {i}", metadata={"source": f"s{i}"})
            for i in range(5)
        ]
        result = self.reranker.rerank("内容", docs, top_k=2)
        self.assertEqual(len(result), 2)


if __name__ == "__main__":
    unittest.main()
