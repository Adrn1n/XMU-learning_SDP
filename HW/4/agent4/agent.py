"""Agent 核心：构建工具、运行可观测的 ReAct 循环（思考 -> 工具调用 -> 工具结果 -> 最终答案）。"""

from typing import Any

from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import BaseTool

from agent4 import config


def build_tools(
    with_search: bool = False, with_doc: bool = False
) -> dict[str, BaseTool]:
    """按需构建工具字典：with_search 添加 Tavily 搜索工具，with_doc 添加文档查询工具，始终添加 Calculator。"""
    from agent4.tools.calculator import Calculator
    from agent4.tools.document_query import DocumentQueryTool
    from agent4.tools.search_tools import build_search_tool

    tools: dict[str, BaseTool] = {}
    if with_search:
        search_tool = build_search_tool()
        tools[search_tool.name] = search_tool
    if with_doc:
        doc_tool = DocumentQueryTool()
        tools[doc_tool.name] = doc_tool
    tools[config.CALC_TOOL_NAME] = Calculator()
    return tools


def prepare_model(llm, tools: dict[str, BaseTool]) -> Any:
    """准备模型：未配置 Key 时使用 ToolSelectionModel；有 bind_tools 的方法则绑定工具。"""
    if llm is None:
        from agent4.llm import ToolSelectionModel

        return ToolSelectionModel(tools)
    bind_tools = getattr(llm, "bind_tools", None)
    if callable(bind_tools):
        return bind_tools(list(tools.values()))
    from agent4.llm import ToolSelectionModel

    return ToolSelectionModel(tools)


def format_step(step: dict) -> str:
    """将 trace 中的一步格式化为可读文本。"""
    step_type = step["type"]
    if step_type == "thinking":
        return f"[思考] {step['content']}"
    if step_type == "tool_call":
        args = ", ".join(f"{key}={value}" for key, value in step["args"].items())
        return f"[工具调用] {step['name']}({args})"
    if step_type == "tool_result":
        return f"[工具结果] {step['name']}: {step['result']}"
    if step_type == "answer":
        return f"[最终答案] {step['content']}"
    return f"[{step_type}] {step}"


def get_memory_history(memory) -> list:
    """从 ConversationBufferMemory 读取历史消息（兼容 load_memory_variables 形式）。"""
    if hasattr(memory, "buffer_as_messages"):
        return list(memory.buffer_as_messages)
    return list(memory.load_memory_variables({}).get("history", []))


def run_agent(
    question: str,
    tools: dict[str, BaseTool],
    llm,
    system_prompt: str | None = None,
    memory=None,
    max_iterations: int | None = None,
) -> tuple[list[dict], str]:
    """运行一次 Agent 对话：返回 (trace, 最终答案)。

    trace 每一步包含：thinking（思考）、tool_call（工具调用）、tool_result（工具结果）、answer（最终答案）。
    """
    if system_prompt is None:
        system_prompt = config.SYSTEM_PROMPT
    model = prepare_model(llm, tools)
    messages: list = [SystemMessage(content=system_prompt)]
    if memory is not None:
        messages.extend(get_memory_history(memory))
    messages.append(HumanMessage(content=question))

    trace: list[dict] = []
    iterations = (
        max_iterations if max_iterations is not None else config.MAX_TOOL_ITERATIONS
    )
    for _ in range(iterations):
        response = model.invoke(messages)
        tool_calls = list(getattr(response, "tool_calls", None) or [])
        if not tool_calls:
            content = (
                response.content
                if isinstance(response.content, str)
                else str(response.content)
            )
            trace.append({"type": "answer", "content": content})
            if memory is not None:
                memory.save_context({"question": question}, {"answer": content})
            return trace, content
        thinking = response.content if isinstance(response.content, str) else ""
        if thinking:
            trace.append({"type": "thinking", "content": thinking})
        # 将带 tool_calls 的 AIMessage 也加入消息列表（OpenAI 兼容接口要求
        # tool 结果必须紧跟对应的 assistant tool_calls 消息）
        messages.append(response)
        for tool_call in tool_calls:
            name = tool_call["name"]
            args = tool_call["args"]
            trace.append({"type": "tool_call", "name": name, "args": args})
            tool = tools[name]
            result = tool.invoke(args)
            result_text = result if isinstance(result, str) else str(result)
            trace.append({"type": "tool_result", "name": name, "result": result_text})
            if result_text.strip() == config.NO_CONTENT_REPLY:
                # 约束：知识库无相关内容时，直接回复该短语，不再让模型补写
                trace.append({"type": "answer", "content": config.NO_CONTENT_REPLY})
                if memory is not None:
                    memory.save_context(
                        {"question": question}, {"answer": config.NO_CONTENT_REPLY}
                    )
                return trace, config.NO_CONTENT_REPLY
            messages.append(
                ToolMessage(
                    content=result_text,
                    tool_call_id=tool_call.get("id", "call_0"),
                    name=name,
                )
            )
    raise RuntimeError("工具调用超过最大迭代次数，请增大 MAX_TOOL_ITERATIONS")
