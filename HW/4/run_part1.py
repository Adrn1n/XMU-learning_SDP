#!/usr/bin/env python3
"""第四次作业 Part 1 入口：简单 Agent（Tavily 搜索 + Calculator）。

运行 config.PART1_QUERIES 中的问题，打印/输出每一步的思考、工具调用、工具结果，
并验证：算术问题必须触发 Calculator 工具。
"""

from agent4 import agent, config, report
from agent4.llm import get_llm, model_label


def verify_query(query: str, trace: list[dict], answer: str) -> list[str]:
    """验证单个问题的约束，返回验证结果行。"""
    lines: list[str] = []
    tool_names = {step["name"] for step in trace if step["type"] == "tool_call"}
    if query == "(124 + 356) * 7.2":
        # 约束：复杂算式必须触发 Calculator 工具
        if config.CALC_TOOL_NAME in tool_names:
            lines.append("验证通过: 算式问题已触发 Calculator 工具")
        else:
            lines.append("验证失败: 算式问题未触发 Calculator 工具")
    else:
        # 约束：需要实时信息的问题必须触发搜索工具
        if tool_names & set(config.SEARCH_TOOL_NAMES):
            lines.append("验证通过: 实时信息问题已触发搜索工具")
        else:
            lines.append("验证失败: 实时信息问题未触发搜索工具")
    return lines


def build_lines() -> list[str]:
    tools = agent.build_tools(with_search=True, with_doc=False)
    llm = get_llm()  # 配置 DASHSCOPE_API_KEY 时用真实模型，否则降级
    lines = [
        "第四次作业 Part 1：简单 Agent（Tavily 搜索 + Calculator）",
        "=" * 60,
        f"可用工具: {', '.join(tools)}",
        f"模型: {model_label(llm)}",
        f"系统提示: {config.SYSTEM_PROMPT}",
        "=" * 60,
    ]
    for query in config.PART1_QUERIES:
        trace, answer = agent.run_agent(query, tools, llm, config.SYSTEM_PROMPT)
        lines.append(f"问题: {query}")
        for step in trace:
            lines.append(agent.format_step(step))
        lines.append(f"最终答案: {answer}")
        lines.extend(verify_query(query, trace, answer))
        lines.append("-" * 60)

    # 补充测试：普通问题直接回答（不调用任何工具）
    query = config.PART1_DIRECT_QUERY
    trace, answer = agent.run_agent(query, tools, llm, config.SYSTEM_PROMPT)
    lines.append(f"补充测试（普通问题，直接回答）: {query}")
    for step in trace:
        lines.append(agent.format_step(step))
    lines.append(f"最终答案: {answer}")
    tool_names = {step["name"] for step in trace if step["type"] == "tool_call"}
    if tool_names:
        lines.append("验证失败: 普通问题不应调用工具")
    else:
        lines.append("验证通过: 普通问题未调用工具，直接回答")
    lines.append("-" * 60)
    return lines


def main() -> None:
    lines = build_lines()
    print("\n".join(lines))
    path = report.write_report("01_agent_part1.txt", lines)
    print(f"已写入: {path}")


if __name__ == "__main__":
    main()
