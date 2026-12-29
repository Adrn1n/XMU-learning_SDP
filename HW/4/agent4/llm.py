"""大模型接入模块。

- get_llm(): 配置 DASHSCOPE_API_KEY 时构造 DashScope（qwen-plus）ChatOpenAI。
- ToolSelectionModel: 确定性降级模型，依据意图路由决定工具调用；
  工具结果返回后生成最终答案。未配置 Key 时使用。
"""

import json
import os

from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_core.tools import BaseTool

from agent4 import config, intents


def get_api_key() -> str:
    """读取 DASHSCOPE_API_KEY（未设置返回空串）。"""
    return os.environ.get(config.LLM_API_KEY_ENV, "")


def get_llm():
    """返回可用大模型；未配置 Key 时返回 None（调用方回退到 ToolSelectionModel）。"""
    api_key = get_api_key()
    if not api_key:
        return None
    import importlib

    module = importlib.import_module("langchain_openai")
    ChatOpenAI = module.ChatOpenAI
    return ChatOpenAI(
        model=config.LLM_MODEL,
        api_key=api_key,
        base_url=config.DASHSCOPE_BASE_URL,
    )


def model_label(llm) -> str:
    """模型显示名称（降级模型或 DashScope 模型名）。"""
    if llm is None:
        return "ToolSelectionModel（确定性降级，未配置 DASHSCOPE_API_KEY）"
    return f"{config.LLM_MODEL}（DashScope 兼容模式）"


def extract_question(messages: list) -> str:
    """取最后一条 HumanMessage 的内容作为当前问题。"""
    for message in reversed(messages):
        if isinstance(message, HumanMessage):
            content = message.content
            return content if isinstance(content, str) else str(content)
    return ""


def format_search_result(result: str) -> str:
    """将搜索工具返回的 JSON 字符串格式化为可读文本；无结果时返回空串。"""
    try:
        data = json.loads(result)
    except (json.JSONDecodeError, TypeError):
        return result
    if not isinstance(data, list) or not data:
        return ""
    lines = []
    for item in data:
        if isinstance(item, dict):
            lines.append(f"- {item.get('title')}: {item.get('content')}")
    return "\n".join(lines)


# 降级模型对普通问题的直接回答（不调用工具）
_DIRECT_ANSWERS = {
    "什么是大语言模型？": "大语言模型（LLM）是在大规模文本上训练、能够理解和生成自然语言的神经网络模型。",
}


class ToolSelectionModel:
    """确定性降级模型：依据意图路由决定工具调用，工具结果之后生成最终答案。"""

    def __init__(self, tools: dict[str, BaseTool]):
        self.tools = tools

    def bind_tools(self, tools: dict[str, BaseTool]):
        """降级模型已内置工具，bind_tools 为无操作。"""
        return self

    def invoke(self, messages: list):
        last = messages[-1] if messages else None
        if isinstance(last, ToolMessage):
            return AIMessage(content=self._final_answer(messages))
        question = extract_question(messages)
        call = intents.select_tool_call(question, self.tools)
        if call is None:
            return AIMessage(content=self._direct_answer(question))
        return AIMessage(
            content=f"需要调用 {call.name} 工具。",
            tool_calls=[
                {
                    "name": call.name,
                    "args": call.args,
                    "id": "call_1",
                    "type": "tool_call",
                }
            ],
        )

    def _final_answer(self, messages: list) -> str:
        """根据最后一条工具结果生成最终答案。"""
        tool_messages = [m for m in messages if isinstance(m, ToolMessage)]
        if not tool_messages:
            return "知识库无相关内容"
        last = tool_messages[-1]
        content = last.content
        if not isinstance(content, str):
            content = str(content)
        if last.name == config.CALC_TOOL_NAME:
            return f"计算结果为 {content}"
        if last.name == config.DOC_TOOL_NAME:
            if content == "知识库无相关内容":
                return "知识库无相关内容"
            return content
        if last.name in config.SEARCH_TOOL_NAMES:
            summary = format_search_result(content)
            if not summary:
                return "搜索未返回结果。"
            return f"根据搜索结果：\n{summary}"
        return content

    def _direct_answer(self, question: str) -> str:
        """普通问题直接回答（不调用工具）；未收录的问题给出说明性回答。"""
        if question in _DIRECT_ANSWERS:
            return _DIRECT_ANSWERS[question]
        return f"（普通问题，直接回答）{question}"
