"""ToolSelectionModel（确定性降级模型）单元测试。"""

import unittest

from agent4 import agent, config
from agent4.llm import ToolSelectionModel
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage


def base_messages(question: str) -> list:
    return [SystemMessage(content="sys"), HumanMessage(content=question)]


class TestToolSelectionModel(unittest.TestCase):
    def test_calculator_flow(self):
        tools = agent.build_tools(with_search=True)
        model = ToolSelectionModel(tools)
        response = model.invoke(base_messages(config.PART1_QUERIES[1]))
        self.assertTrue(response.tool_calls)
        self.assertEqual(response.tool_calls[0]["name"], config.CALC_TOOL_NAME)
        messages = base_messages(config.PART1_QUERIES[1])
        messages.append(
            ToolMessage(
                content="3456.0", tool_call_id="call_1", name=config.CALC_TOOL_NAME
            )
        )
        final = model.invoke(messages)
        self.assertFalse(final.tool_calls)
        self.assertEqual(final.content, "计算结果为 3456.0")

    def test_doc_no_content_flow(self):
        tools = agent.build_tools(with_doc=True)
        model = ToolSelectionModel(tools)
        question = "请查询明朝的兵器。"
        response = model.invoke(base_messages(question))
        self.assertEqual(response.tool_calls[0]["name"], config.DOC_TOOL_NAME)
        messages = base_messages(question)
        messages.append(
            ToolMessage(
                content="知识库无相关内容",
                tool_call_id="call_1",
                name=config.DOC_TOOL_NAME,
            )
        )
        final = model.invoke(messages)
        self.assertEqual(final.content, "知识库无相关内容")


class TestDirectAnswer(unittest.TestCase):
    def test_plain_question_no_tool_call(self):
        tools = agent.build_tools(with_search=True)
        model = ToolSelectionModel(tools)
        response = model.invoke(base_messages(config.PART1_DIRECT_QUERY))
        self.assertFalse(response.tool_calls)
        self.assertEqual(response.content, "大语言模型（LLM）是在大规模文本上训练、能够理解和生成自然语言的神经网络模型。")


if __name__ == "__main__":
    unittest.main()
