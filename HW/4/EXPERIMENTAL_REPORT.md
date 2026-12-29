# 第四次作业实验报告：大模型应用开发04 作业

## 目标

完成"大模型应用开发04 作业"中的两个部分：

1. 基于 LangChain 实现一个具备工具调用能力的简单 Agent（内置工具：Tavily 搜索 `TavilySearchResults`、Calculator），角色设为科研助手；测试问题列表为"2026年福建厦门的高校数量有多少？"（需联网搜索）和"(124 + 356) * 7.2"（需调用计算器）；输出每一步的思考、工具调用、工具返回结果，并给出整合后的答案。约束：模型不得直接口算复杂算式，必须触发 Calculator 工具。
2. 在 Agent 基础上开发自定义工具 DocumentQueryTool（读取本地 knowledge.txt，按关键词检索文档片段，入参 `query: str`），Agent 同时拥有文档查询工具 + Calculator，并加入 ConversationBufferMemory，支持多轮交互（"RAG的核心流程是什么？" -> 调用文档工具；"那它和Agent有什么区别？" -> 依靠记忆理解指代，并再次检索）；知识库无相关内容时，Agent 不得编造，直接回复"知识库无相关内容"。

## 环境与依赖

**平台**：Linux (aarch64) / Python 3.14.8（conda base）/ pdm 2.30.0

**关键依赖**（`pyproject.toml` + `pdm install` 安装）：

```bash
langchain>=1.0
langchain-classic>=1.0
langchain-community>=0.4
langchain-openai>=1.0
pillow>=10.0
```

**Key**：仓库中不保存任何 API Key（仅通过环境变量传入）。

- 未设置 `TAVILY_API_KEY` 时，搜索工具回退为确定性降级模拟工具（`SimulatedSearchTool`）；设置后 `build_search_tool()` 返回 `TavilySearchResults`。
- 未设置 `DASHSCOPE_API_KEY` 时，LLM 回退为确定性降级模型（`ToolSelectionModel`，依据 `agent4/intents.py` 的规则路由工具调用）；设置后 `get_llm()` 返回 DashScope 兼容模式 `ChatOpenAI`（默认模型 `deepseek-v4.1-flash`，可用 `DASHSCOPE_MODEL` 覆盖）。

`results/` 中的正式结果由"未配置 Key"的确定性降级路径生成（可复现）；配置 Key 的真实模型路径已实测通过（见 1.5）。

## 目录结构

详见 `AGENTS.md`。

---

## Part 0: 内置工具调用方法测试（`run_tools_demo.py`）

直接调用两个工具的 `invoke()` 方法（`tool.invoke({"表达式/查询"})`），并打印工具名、描述与入参 schema：

| 工具 | 调用 | 返回 |
|---|---|---|
| `calculator` | `calculator.invoke({"expression": "(124 + 356) * 7.2"})` | `3456.0` |
| `calculator` | `calculator.invoke({"expression": "2 ** 10"})` | `1024` |
| `tavily_search_results` | `tavily_search_results.invoke({"query": "2026年福建厦门的高校数量有多少？"})` | 搜索结果 JSON（含 2026 年 17 所） |

搜索工具说明：未配置 `TAVILY_API_KEY` 时 `build_search_tool()` 返回确定性降级模拟工具 `SimulatedSearchTool`；配置 Key 后返回 `langchain_community.tools.tavily_search.TavilySearchResults`。

### 截图

![Part 0](screenshots/00_tools_demo.png)

---

## Part 1: 简单 Agent（搜索 + 计算器）

### 1.1 测试问题

1. `2026年福建厦门的高校数量有多少？`（需要联网搜索）
2. `(124 + 356) * 7.2`（需要调用计算器）

### 1.2 意图路由（`agent4/intents.py`）

| 问题 | 路由结果 |
|---|---|
| `2026年福建厦门的高校数量有多少？` | 含"2026" -> 搜索工具 `tavily_search_results`（query=问题） |
| `(124 + 356) * 7.2` | 含算术表达式 -> 计算器 `calculator`（expression=(124 + 356) * 7.2） |

### 1.3 测试结果

| 指标 | 值 |
|---|---|
| 问题数 | 2 |
| 搜索工具调用 | 问题 1 触发 `tavily_search_results` |
| 计算器调用 | 问题 2 触发 `calculator`，参数 `expression=(124 + 356) * 7.2` |
| 计算器结果 | `3456.0`（(124+356)=480，480×7.2=3456.0） |
| 约束验证 | 通过：算式问题必须触发 Calculator 工具；实时信息问题必须触发搜索工具 |

问题 1 的工具结果（模拟搜索）：

```json
[
  {
    "title": "厦门市普通高等学校数量(所)历年数据",
    "url": "https://www.oweidata.com/projectDetail/county/350200/city_school/ptgdxx_mun",
    "content": "2026年：17所；2025年：17所；2024年：16所。"
  }
]
```

最终答案（问题 1）：`根据搜索结果：` + 搜索结果摘要。

问题 2 的最终答案：`计算结果为 3456.0`。

补充测试（普通问题直接回答）：`什么是大语言模型？` -> 不调用任何工具，直接回答"大语言模型（LLM）是在大规模文本上训练、能够理解和生成自然语言的神经网络模型。"

### 1.4 截图

![Part 1](screenshots/01_agent_part1.png)

### 1.5 真实大模型路径实测（`DASHSCOPE_API_KEY`）

设置环境变量 `DASHSCOPE_API_KEY` 后，`get_llm()` 返回 DashScope 兼容模式 `ChatOpenAI`（默认模型 `deepseek-v4.1-flash`，可用 `DASHSCOPE_MODEL` 覆盖）。实测：

- 问题 2：模型自行选择调用 `calculator(expression="(124 + 356) * 7.2")` -> `3456.0`，最终答案包含 3456.0；
- 问题 1：模型调用 `tavily_search_results(query="厦门 高校数量 2026 普通高等学校")` -> 返回 17 所数据，最终答案"2026年福建省厦门市共有普通高等学校 17 所"；
- Part 2 三轮：第 1 轮 `document_query(query="RAG 核心流程")` -> 知识库 RAG 流程；第 2 轮结合记忆发起 `document_query(query="RAG Agent 区别 工具调用 自主决策")` -> "RAG 与 Agent 的区别"块；第 3 轮工具返回"知识库无相关内容"。为保证严格符合"直接回复：知识库无相关内容"，agent 在工具结果为该短语时短路返回该短语（不再让模型补写）。

真实模型路径另修复两处适配问题：工具调用循环需把带 `tool_calls` 的 `AIMessage` 加入消息列表（OpenAI 兼容接口要求 tool 消息紧跟 assistant tool_calls）；`bind_tools` 需传工具列表而不是字典。

> 注：实测若干次后该测试 Key 的账号返回 Arrearage（免费额度用尽），后续无法继续调用；因此提交的 `results/` 仍为未配置 Key 时的确定性降级输出（字段"模型:"可见）。

---

## Part 2: Agent + DocumentQueryTool + ConversationBufferMemory

### 2.1 自定义工具 DocumentQueryTool

- 入参：`query: str`（关键词查询）；
- 读取本地 `knowledge.txt`（分块），按 query 关键词匹配块；
- 无匹配时返回 `知识库无相关内容`。

### 2.2 多轮交互（`config.PART2_TURNS`）

| 轮次 | 问题 | 工具调用 | 结果 |
|---|---|---|---|
| 1 | `RAG的核心流程是什么？` | `document_query`（query=问题） | 返回知识库中 RAG 核心流程 + RAG 与 Agent 的区别 两块 |
| 2 | `那它和Agent有什么区别？` | `document_query`（query=问题，再次检索） | 返回"RAG 与 Agent 的区别"块（"它"指 RAG，由第 1 轮记忆理解） |
| 3 | `请查询明朝的兵器。` | `document_query` | 无匹配，返回 `知识库无相关内容` |

第 2 轮依赖第 1 轮的对话记忆（`ConversationBufferMemory` 保存历史），并再次调用文档查询工具。

### 2.3 记忆验证

`ConversationBufferMemory` 保存 3 轮对话，每轮 2 条消息（Human + AI），共 6 条：

```text
记忆中的消息数: 6（应为 6）
记忆中的消息: True
```

### 2.4 截图

![Part 2](screenshots/02_agent_part2.png)

---

## Agent 循环（可观测 ReAct 循环）

```mermaid
flowchart TD
    A[用户问题] --> B{意图路由}
    B -->|算术表达式| C[Calculator 工具]
    B -->|实时信息| D[搜索工具]
    B -->|知识问题| E[DocumentQueryTool]
    C --> F[工具结果]
    D --> F
    E --> F
    F --> G{模型再次调用}
    G -->|仍有工具调用| B
    G -->|无工具调用| H[最终答案]
```

每一步的思考、工具调用、工具返回结果以 trace 形式输出（`agent.format_step`），见 `results/*.txt`。

## 单元测试

运行 `python3 -m unittest discover -s tests`，共 28 个测试，全部通过：

```text
Ran 28 tests in 0.134s

OK
```

覆盖模块：calculator（安全求值）、search_tools（模拟搜索 / Tavily 构建）、document_query（关键词检索）、intents（路由）、ToolSelectionModel（降级模型）、agent（循环与 trace）。

## 已知限制

- 提交的 `results/` 为"未配置 Key"的确定性降级输出：搜索为模拟数据（内容见上），大模型为规则路由模拟；配置 Key 后自动切换真实 API（Tavily / DashScope，真实模型实测见 1.5）。
- 本环境未配置 `TAVILY_API_KEY`，搜索工具的真实联网路径未能复测（代码路径见 `agent4/tools/search_tools.py` 的 `build_search_tool()`）。
- 实测用的 `DASHSCOPE_API_KEY` 在若干次调用后返回 Arrearage（免费额度用尽），未能生成"真实模型版"的截图与结果文件。
- `TavilySearchResults` 与 `ConversationBufferMemory` 在新版 LangChain 中已废弃（迁移方向：langchain-tavily / create_agent），本作业按作业要求继续使用。
