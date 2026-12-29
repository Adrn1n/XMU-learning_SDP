#!/usr/bin/env python3
"""第四次作业 Part 2 入口：Agent + 自定义文档查询工具 DocumentQueryTool + ConversationBufferMemory。

多轮交互：第 1 轮查询 RAG 的核心流程（调用文档工具）；第 2 轮“那它和Agent有什么区别？”（依靠记忆理解指代，并再次检索）；第 3 轮查询无相关内容（应回复“知识库无相关内容”）。
"""

from agent4 import agent, config, report
from agent4.llm import get_llm, model_label
from langchain_classic.memory import ConversationBufferMemory


def build_lines() -> list[str]:
    tools = agent.build_tools(with_doc=True, with_search=False)
    llm = get_llm()  # 配置 DASHSCOPE_API_KEY 时用真实模型，否则降级
    memory = ConversationBufferMemory()
    system_prompt = (
        config.SYSTEM_PROMPT
        + " 你拥有多轮对话记忆，后续问题中的指代（如“它”）应结合历史对话理解。"
    )
    lines = [
        "第四次作业 Part 2：Agent + DocumentQueryTool + ConversationBufferMemory",
        "=" * 60,
        f"可用工具: {', '.join(tools)}",
        f"模型: {model_label(llm)}",
        f"系统提示: {system_prompt}",
        "=" * 60,
    ]
    for index, turn in enumerate(config.PART2_TURNS, start=1):
        trace, answer = agent.run_agent(turn, tools, llm, system_prompt, memory=memory)
        lines.append(f"第 {index} 轮问题: {turn}")
        for step in trace:
            lines.append(agent.format_step(step))
        lines.append(f"最终答案: {answer}")
        if turn == "请查询明朝的兵器。":
            if answer == "知识库无相关内容":
                lines.append(
                    "验证通过: 知识库无相关内容时 Agent 不编造，直接回复该短语"
                )
            else:
                lines.append("验证失败: 知识库无相关内容时 Agent 应直接回复该短语")
        lines.append("-" * 60)
    history = memory.buffer_as_messages
    lines.append(
        f"记忆中的消息数: {len(history)}（应为 {2 * len(config.PART2_TURNS)}）"
    )
    lines.append(f"记忆中的消息: {len(history) == 2 * len(config.PART2_TURNS)}")
    return lines


def main() -> None:
    lines = build_lines()
    print("\n".join(lines))
    path = report.write_report("02_agent_part2.txt", lines)
    print(f"已写入: {path}")


if __name__ == "__main__":
    main()
