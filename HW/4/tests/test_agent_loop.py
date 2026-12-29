"""Agent 循环单元测试。"""

import unittest

from agent4 import agent, config


class TestRunAgent(unittest.TestCase):
    def test_arithmetic_question_must_call_calculator(self):
        tools = agent.build_tools(with_search=True)
        trace, answer = agent.run_agent(
            config.PART1_QUERIES[1], tools, None, config.SYSTEM_PROMPT
        )
        tool_calls = [step for step in trace if step["type"] == "tool_call"]
        self.assertEqual(tool_calls[0]["name"], config.CALC_TOOL_NAME)
        self.assertEqual(tool_calls[0]["args"], {"expression": "(124 + 356) * 7.2"})
        self.assertIn("3456.0", answer)

    def test_search_question_must_call_search_tool(self):
        tools = agent.build_tools(with_search=True)
        trace, answer = agent.run_agent(
            config.PART1_QUERIES[0], tools, None, config.SYSTEM_PROMPT
        )
        tool_names = {step["name"] for step in trace if step["type"] == "tool_call"}
        self.assertTrue(tool_names & set(config.SEARCH_TOOL_NAMES))

    def test_part2_no_content_constraint(self):
        tools = agent.build_tools(with_doc=True)
        trace, answer = agent.run_agent(
            "请查询明朝的兵器。", tools, None, config.SYSTEM_PROMPT
        )
        self.assertEqual(answer, "知识库无相关内容")


if __name__ == "__main__":
    unittest.main()
