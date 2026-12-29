"""确定性意图路由（降级模型使用）。

未配置 Key 时，用这些规则决定问题应该调用哪个工具，
保证作业测试的确定性。规则如下（按优先级）：
1. 问题含算术表达式 -> calculator 工具；
2. 问题需要实时信息（含“2026”/查询类词）且存在搜索工具 -> 搜索工具；
3. 存在文档查询工具时，其余问题 -> 文档查询工具；
4. 以上都不匹配 -> 不调用工具，直接回答。
"""

import re
from dataclasses import dataclass

from agent4 import config

# 数字与运算符之间的算术表达式特征（如 124 + 356, (124 + 356) * 7.2）
_ARITHMETIC_RE = re.compile(r"\d\s*[-+*/^]\s*\d")

# “2026”出现或查询实时信息类词（中文无词边界，直接匹配关键词）
_SEARCH_HINT_RE = re.compile(r"(多少|几家|几个|数量|排名|最新|今天|当前|现行|天气|新闻)")


@dataclass
class ToolCall:
    """意图路由结果：工具名 + 工具入参。"""

    name: str
    args: dict


def has_arithmetic(question: str) -> bool:
    """判断问题是否包含算术表达式。"""
    return bool(_ARITHMETIC_RE.search(question))


def extract_expression(question: str) -> str:
    """提取算术表达式字符串（整个问题即算术表达式时返回该问题）。"""
    if has_arithmetic(question):
        return question.strip()
    match = _ARITHMETIC_RE.search(question)
    return match.group(0) if match else question.strip()


def requires_search(question: str) -> bool:
    """判断问题是否需要实时信息（联网搜索）。"""
    return "2026" in question or bool(_SEARCH_HINT_RE.search(question))


def find_search_tool_name(tools: dict) -> str | None:
    """在工具字典中找到搜索工具的名称（若存在）。"""
    for name in config.SEARCH_TOOL_NAMES:
        if name in tools:
            return name
    return None


def select_tool_call(question: str, tools: dict) -> ToolCall | None:
    """根据问题与可用工具选择一次工具调用；无工具调用时返回 None。"""
    if has_arithmetic(question):
        return ToolCall(
            name=config.CALC_TOOL_NAME,
            args={"expression": extract_expression(question)},
        )
    search_name = find_search_tool_name(tools)
    if search_name is not None and requires_search(question):
        return ToolCall(name=search_name, args={"query": question})
    if config.DOC_TOOL_NAME in tools:
        return ToolCall(name=config.DOC_TOOL_NAME, args={"query": question})
    return None
