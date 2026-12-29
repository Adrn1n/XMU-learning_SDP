"""搜索工具：配置 TAVILY_API_KEY 时使用 TavilySearchResults（langchain_community）；未配置时使用确定性降级模拟工具。"""

import contextlib
import json
import os
from typing import Any

from langchain_core.tools import ArgsSchema, BaseTool
from pydantic import BaseModel, Field

from agent4 import config

# 确定性降级模拟结果（仅用于未配置 TAVILY_API_KEY 时的演示）
SIMULATED_SEARCH_RESULTS: dict[str, list[dict[str, Any]]] = {
    "2026年福建厦门的高校数量有多少": [
        {
            "title": "厦门市普通高等学校数量(所)历年数据",
            "url": "https://www.oweidata.com/projectDetail/county/350200/city_school/ptgdxx_mun",
            "content": "2026年：17所；2025年：17所；2024年：16所。",
        },
    ],
}


class SearchInput(BaseModel):
    """搜索工具入参：query。"""

    query: str = Field(description="search query to look up")


def _normalize_query(query: str) -> str:
    """去除首尾空白与常见句尾标点，用于模拟结果表的精确匹配。"""
    return query.strip().rstrip("？。!?…")


class SimulatedSearchTool(BaseTool):
    """SimulatedSearchTool：确定性降级搜索工具，返回模拟结果（未配置 Key 时使用）。"""

    name: str = "tavily_search_results"
    description: str = (
        "确定性降级搜索工具（未配置 TAVILY_API_KEY 时使用）：返回模拟搜索结果"
    )
    args_schema: ArgsSchema | None = SearchInput

    def _run(self, query: str) -> str:
        normalized = _normalize_query(query)
        results = SIMULATED_SEARCH_RESULTS.get(normalized, [])
        # 模糊匹配：查询同时包含"厦门"与"高校"关键词时，返回对应模拟结果
        if not results and "厦门" in normalized and "高校" in normalized:
            results = next(iter(SIMULATED_SEARCH_RESULTS.values()))
        return json.dumps(results, ensure_ascii=False, indent=2)


def get_tavily_key() -> str:
    """读取 TAVILY_API_KEY（未设置返回空串）。"""
    return os.environ.get(config.TAVILY_API_KEY_ENV, "")


def build_search_tool() -> BaseTool:
    """构建搜索工具：配置 Key 时返回 TavilySearchResults；未配置时返回 SimulatedSearchTool。"""
    if not get_tavily_key():
        return SimulatedSearchTool()
    try:
        from langchain_community.tools.tavily_search import TavilySearchResults
    except ImportError:
        return SimulatedSearchTool()
    tool = TavilySearchResults(
        max_results=5, search_depth="advanced", include_answer=True
    )
    with contextlib.suppress(Exception):
        # 部分版本不允许改名，静默跳过
        tool.name = config.SEARCH_TOOL_NAMES[0]
    return tool
