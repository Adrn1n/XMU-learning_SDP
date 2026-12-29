"""大模型接入模块。

- get_llm(): 从环境变量读取 Key；可用时构造 DashScope 适配器。
- RuleBasedLLM: 确定性降级，依据检索上下文生成答案（未配置 Key 时使用）。
- build_messages(): 构造 System + 历史 + 当前问题消息列表。
"""

import os

from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage

from rag3 import config


def get_api_key() -> str:
    """读取 DASHSCOPE_API_KEY（未设置返回空串）。"""
    return os.environ.get("DASHSCOPE_API_KEY", "")


def build_messages(
    system_prompt: str,
    history: list[BaseMessage] | None,
    question: str,
) -> list[BaseMessage]:
    """构造消息列表：SystemMessage + 历史消息 + 当前 HumanMessage。"""
    messages: list[BaseMessage] = [SystemMessage(content=system_prompt)]
    if history:
        messages.extend(history)
    messages.append(HumanMessage(content=question))
    return messages


class RuleBasedLLM:
    """确定性降级大模型：将 context_docs 中所有片段拼接为答案。"""

    def generate(self, messages, context_docs) -> str:
        """将 context_docs 中所有片段拼接为答案（截取前 MAX_ANSWER_CHARS）。"""
        if not context_docs:
            return "未找到相关内容。"
        text = "\n".join(doc.page_content.strip() for doc in context_docs)
        if len(text) > config.MAX_ANSWER_CHARS:
            text = text[: config.MAX_ANSWER_CHARS] + "..."
        return text


class DashScopeLLM:
    """基于 DashScope Generation 的轻量适配器（配置 Key 后使用）。"""

    def __init__(self, model: str, api_key: str):
        self.model = model
        self.api_key = api_key

    def generate(self, messages, context_docs) -> str:
        """把消息列表拼接为 prompt 后调用 qwen 模型。"""
        import dashscope
        from dashscope import Generation

        dashscope.api_key = self.api_key
        text = "\n".join(str(message.content) for message in messages)
        response = Generation.call(model=self.model, prompt=text)
        output = getattr(response, "output", None)
        if output is None:
            return str(response)
        return output.text


def get_llm():
    """返回可用大模型；未配置 Key 时返回 None。"""
    if not get_api_key():
        return None
    return DashScopeLLM(model=config.LLM_MODEL, api_key=get_api_key())
