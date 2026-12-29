#!/usr/bin/env python3
"""第四次作业 Part 0 入口：内置工具调用方法测试。

演示 Calculator 与 Tavily 搜索工具（未配置 TAVILY_API_KEY 时为确定性降级模拟工具）
的直接调用方法：打印工具名称、描述、入参 schema 与 invoke() 返回结果。
"""

import json

from agent4 import agent, config, report
from agent4.tools.search_tools import get_tavily_key


def describe_tool(tool) -> list[str]:
    """输出工具的名称、描述与入参 schema。"""
    return [
        f"  name: {tool.name}",
        f"  description: {tool.description}",
        f"  args: {json.dumps(tool.args, ensure_ascii=False)}",
    ]


def build_lines() -> list[str]:
    tools = agent.build_tools(with_search=True, with_doc=False)
    calculator = tools[config.CALC_TOOL_NAME]
    search_tool = next(
        tool for name, tool in tools.items() if name in config.SEARCH_TOOL_NAMES
    )

    lines = [
        "第四次作业 Part 0：内置工具调用方法测试（Calculator / TavilySearchResults）",
        "=" * 60,
        "[1] Calculator 工具（数学计算）",
        *describe_tool(calculator),
        '  调用: calculator.invoke({"expression": "(124 + 356) * 7.2"})',
        f"  返回: {calculator.invoke({'expression': '(124 + 356) * 7.2'})}",
        '  调用: calculator.invoke({"expression": "2 ** 10"})',
        f"  返回: {calculator.invoke({'expression': '2 ** 10'})}",
        "=" * 60,
        "[2] Tavily 搜索工具（TavilySearchResults，联网搜索）",
    ]
    if get_tavily_key():
        lines.append(
            "  后端: TavilySearchResults（已配置 TAVILY_API_KEY，真实联网搜索）"
        )
    else:
        lines.append(
            "  后端: SimulatedSearchTool（未配置 TAVILY_API_KEY，确定性降级模拟）"
            "；配置 Key 后 build_search_tool() 返回 TavilySearchResults"
        )
    lines.extend(describe_tool(search_tool))
    query = config.PART1_QUERIES[0]
    lines.append(f'  调用: {search_tool.name}.invoke({{"query": "{query}"}})')
    lines.append(f"  返回: {search_tool.invoke({'query': query})}")
    return lines


def main() -> None:
    lines = build_lines()
    print("\n".join(lines))
    path = report.write_report("00_tools_demo.txt", lines)
    print(f"已写入: {path}")


if __name__ == "__main__":
    main()
