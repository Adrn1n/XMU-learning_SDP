"""chat_models 模块单元测试。"""

import unittest

from langchain_core.documents import Document
from langchain_core.messages import HumanMessage, SystemMessage
from rag3 import chat_models


class TestBuildMessages(unittest.TestCase):
    def test_structure(self):
        messages = chat_models.build_messages("你是助手", None, "你好")
        self.assertIsInstance(messages[0], SystemMessage)
        self.assertIsInstance(messages[-1], HumanMessage)
        self.assertEqual(messages[-1].content, "你好")


class TestRuleBasedLLM(unittest.TestCase):
    def test_answer_from_context(self):
        doc = Document(page_content="知识库片段内容")
        llm = chat_models.RuleBasedLLM()
        answer = llm.generate([], [doc])
        self.assertEqual(answer, "知识库片段内容")

    def test_no_context(self):
        llm = chat_models.RuleBasedLLM()
        self.assertEqual(llm.generate([], []), "未找到相关内容。")


if __name__ == "__main__":
    unittest.main()
