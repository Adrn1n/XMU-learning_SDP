"""DocumentQueryTool 单元测试。"""

import unittest

from agent4.tools.document_query import DocumentQueryTool, extract_keywords


class TestExtractKeywords(unittest.TestCase):
    def test_extracts_keywords(self):
        keywords = extract_keywords("RAG的核心流程是什么？")
        self.assertIn("RAG", keywords)

    def test_filters_stopwords(self):
        self.assertEqual(extract_keywords("的"), [])


class TestDocumentQueryTool(unittest.TestCase):
    def setUp(self):
        self.tool = DocumentQueryTool()

    def test_query_rag_process(self):
        result = self.tool.invoke({"query": "RAG的核心流程是什么？"})
        self.assertIn("核心流程", result)
        self.assertNotEqual(result, "知识库无相关内容")

    def test_query_no_match(self):
        result = self.tool.invoke({"query": "请查询明朝的兵器。"})
        self.assertEqual(result, "知识库无相关内容")


if __name__ == "__main__":
    unittest.main()
