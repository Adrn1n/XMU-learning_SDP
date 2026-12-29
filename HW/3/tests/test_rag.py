"""rag 模块单元测试（使用轻量 fake 检索器）。"""

import unittest

from langchain_core.documents import Document
from rag3 import rag


class FakeRetriever:
    """简单 fake 检索器：始终返回固定文档。"""

    def __init__(self, docs):
        self.docs = docs

    def invoke(self, question, config=None):
        return list(self.docs)


def make_doc(text: str, source: str) -> Document:
    return Document(page_content=text, metadata={"source": source})


class TestBaseRAG(unittest.TestCase):
    def test_answer_from_top_doc(self):
        doc = make_doc("最相关的知识片段", "a.txt")
        system = rag.BaseRAG(FakeRetriever([doc]))
        answer = system.ask("任意问题")
        self.assertEqual(answer, "最相关的知识片段")


class TestOptimizedRAG(unittest.TestCase):
    def test_history_accumulates(self):
        from rag3 import embedders, rerankers

        embeddings, _ = embedders.get_embeddings()
        reranker = rerankers.ScoreReranker(embeddings)
        doc = make_doc("最相关的知识片段", "a.txt")
        system = rag.OptimizedRAG(FakeRetriever([doc]), reranker)
        answer, history = system.ask("任意问题")
        self.assertEqual(answer, "最相关的知识片段")
        self.assertEqual(len(history), 2)
        answer2, history2 = system.ask("另一个问题", history)
        self.assertEqual(len(history2), 4)
        self.assertIsInstance(history2[-1].content, str)


if __name__ == "__main__":
    unittest.main()
