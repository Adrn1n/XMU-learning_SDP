"""搜索工具单元测试（确定性降级模拟工具 + 真实 TavilySearchResults 构建）。"""

import json
import os
import unittest
from unittest import mock

from agent4.tools.search_tools import SimulatedSearchTool, build_search_tool

KNOWN_QUERY = "2026年福建厦门的高校数量有多少？"


class TestSimulatedSearchTool(unittest.TestCase):
    def setUp(self):
        self.tool = SimulatedSearchTool()

    def test_invoke_known_query(self):
        result = self.tool.invoke({"query": KNOWN_QUERY})
        data = json.loads(result)
        self.assertEqual(len(data), 1)
        self.assertIn("17", data[0]["content"])

    def test_invoke_unknown_query(self):
        result = self.tool.invoke({"query": "不存在的查询xyz"})
        self.assertEqual(json.loads(result), [])


class TestBuildSearchTool(unittest.TestCase):
    def test_no_key_returns_simulated(self):
        env = {k: v for k, v in os.environ.items() if k != "TAVILY_API_KEY"}
        with mock.patch.dict(os.environ, env, clear=True):
            tool = build_search_tool()
            self.assertIsInstance(tool, SimulatedSearchTool)

    def test_with_key_returns_tavily(self):
        env = {k: v for k, v in os.environ.items() if k != "TAVILY_API_KEY"}
        env["TAVILY_API_KEY"] = "tvly-test-key"
        with mock.patch.dict(os.environ, env, clear=True):
            tool = build_search_tool()
            self.assertNotIsInstance(tool, SimulatedSearchTool)
            self.assertIn("tavily", tool.name)


if __name__ == "__main__":
    unittest.main()
