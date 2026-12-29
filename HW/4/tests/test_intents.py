"""意图路由单元测试。"""

import unittest

from agent4 import agent, config, intents


def unwrap_call(call):
    """断言 select_tool_call 返回非空，并取出调用。"""
    if call is None:
        raise AssertionError("expected a tool call")
    return call


class TestHasArithmetic(unittest.TestCase):
    def test_with_arithmetic(self):
        self.assertTrue(intents.has_arithmetic("(124 + 356) * 7.2"))

    def test_without_arithmetic(self):
        self.assertFalse(intents.has_arithmetic("RAG的核心流程是什么？"))


class TestRequiresSearch(unittest.TestCase):
    def test_chinese_hint(self):
        self.assertTrue(intents.requires_search("厦门有多少所高校？"))

    def test_year_hint(self):
        self.assertTrue(intents.requires_search("2026年福建厦门的高校数量有多少？"))

    def test_non_search_question(self):
        self.assertFalse(intents.requires_search("RAG的核心流程是什么？"))


class TestSelectToolCall(unittest.TestCase):
    def test_search_question_routes_to_search_tool(self):
        tools = agent.build_tools(with_search=True)
        call = unwrap_call(intents.select_tool_call(config.PART1_QUERIES[0], tools))
        self.assertEqual(call.name, "tavily_search_results")
        self.assertEqual(call.args, {"query": config.PART1_QUERIES[0]})

    def test_arithmetic_question_routes_to_calculator(self):
        tools = agent.build_tools(with_search=True)
        call = unwrap_call(intents.select_tool_call(config.PART1_QUERIES[1], tools))
        self.assertEqual(call.name, config.CALC_TOOL_NAME)
        self.assertEqual(call.args, {"expression": "(124 + 356) * 7.2"})

    def test_knowledge_question_routes_to_doc_tool(self):
        tools = agent.build_tools(with_doc=True)
        call = unwrap_call(intents.select_tool_call("RAG的核心流程是什么？", tools))
        self.assertEqual(call.name, config.DOC_TOOL_NAME)
        self.assertEqual(call.args, {"query": "RAG的核心流程是什么？"})


if __name__ == "__main__":
    unittest.main()
