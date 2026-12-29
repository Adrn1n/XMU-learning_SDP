# 第四次作业（大模型应用开发04 作业）说明

本目录是第四次作业（大模型应用开发04 作业）的完整交付物：
基于 LangChain 实现一个具备工具调用能力的简单 Agent，
并在此基础上开发自定义工具 DocumentQueryTool、加入 ConversationBufferMemory 多轮对话。

## 项目结构说明

```text
4/
├── AGENTS.md              # 本说明：结构、职责说明
├── EXPERIMENTAL_REPORT.md # 实验报告：分部分的测试结果与截图引用
├── pyproject.toml         # pdm 项目配置（依赖：langchain 等）
├── knowledge.txt          # 本地知识库（DocumentQueryTool 读取的 RAG 文档）
├── run_tools_demo.py     # Part 0 入口：内置工具调用方法测试（Calculator / TavilySearchResults）-> results/00_tools_demo.txt
├── run_part1.py          # Part 1 入口：简单 Agent（搜索 + 计算器）测试 -> results/01_agent_part1.txt
├── run_part2.py          # Part 2 入口：Agent + 文档查询工具 + ConversationBufferMemory -> results/02_agent_part2.txt
├── gen_screenshots.py    # 读取 results/ 文本渲染为 screenshots/ 下的 PNG
├── agent4/                # 代码包（模块化，职责单一）
│   ├── config.py          # 路径与超参数（全大写常量，集中管理，避免写死）
│   ├── intents.py         # 确定性意图路由（降级模型使用）：算术 -> calculator，实时信息 -> 搜索，其余 -> 文档查询
│   ├── llm.py             # 大模型接入：get_llm()（配置 Key 时构造 DashScope ChatOpenAI）；ToolSelectionModel（确定性降级模型）
│   ├── agent.py           # 工具构建、Agent 循环（思考 -> 工具调用 -> 工具结果 -> 最终答案）与 trace 格式化
│   ├── report.py          # 轻量报告输出（results/ 下的 txt）
│   └── tools/
│       ├── calculator.py  # Calculator 工具（安全求解算术表达式，仅允许数字运算）
│       ├── search_tools.py# 搜索工具：配置 TAVILY_API_KEY 时返回 TavilySearchResults；未配置时返回确定性降级模拟工具
│       └── document_query.py # DocumentQueryTool（读取 knowledge.txt，按关键词检索文档片段）
├── tests/                 # unittest 单元测试
├── results/               # 各部分的文本报告（txt）
└── screenshots/           # 各部分的效果截图（png）
```

## 各文件职责

- `AGENTS.md` — 本说明：解释目录结构、每个文件的用途。
- `EXPERIMENTAL_REPORT.md` — 实验报告：分部分的测试结果、截图引用与结论。
- `pyproject.toml` — pdm 项目配置与依赖。
- `knowledge.txt` — 本地知识库（RAG 流程 + RAG 与 Agent 的区别）。
- `run_tools_demo.py` — Part 0 入口：直接调用 Calculator 与 Tavily 搜索工具（`tool.invoke(...)`），打印工具名/描述/入参 schema 与返回结果，验证"调用方法"。
- `run_part1.py` — Part 1 入口：构造搜索 + 计算器两个工具的 Agent，运行 `config.PART1_QUERIES` 中的问题，输出思考/工具调用/工具结果/最终答案，并验证工具调用约束；另补充测试 `config.PART1_DIRECT_QUERY`（普通问题直接回答，不调用工具）。
- `run_part2.py` — Part 2 入口：构造文档查询工具 + 计算器两个工具的 Agent，使用 `ConversationBufferMemory` 保存多轮对话，依次运行 `config.PART2_TURNS` 中的问题。
- `gen_screenshots.py` — 读取 `results/` 下的 txt，渲染为 `screenshots/` 下的 PNG（终端风格：深色背景 + 等宽字体）。
- `agent4/config.py` — 全部路径与超参数（全大写常量）。
- `agent4/intents.py` — 意图路由规则（未配置 Key 时使用的确定性降级模型依据此路由决定工具调用）。
- `agent4/llm.py` — 大模型接入：`get_llm()`（配置 Key 时构造 DashScope ChatOpenAI）；`ToolSelectionModel`（确定性降级模型，输出 AIMessage 的 tool_calls，工具结果返回后生成最终答案）。
- `agent4/agent.py` — `build_tools()` 构建工具字典；`run_agent()` 运行可观测的 ReAct 循环，trace 每一步含 thinking / tool_call / tool_result / answer；`format_step()` 将 trace 格式化为文本。
- `agent4/report.py` — `write_report()`：将多行文本写入 `results/`。
- `agent4/tools/calculator.py` — Calculator 工具：AST 安全求值（仅允许数字常量、四则运算、幂运算、正负号）。
- `agent4/tools/search_tools.py` — `build_search_tool()`：配置 `TAVILY_API_KEY` 时返回 `TavilySearchResults`；未配置时返回 `SimulatedSearchTool`（确定性模拟结果）。
- `agent4/tools/document_query.py` — `DocumentQueryTool`：读取 `knowledge.txt` 分块，按 query 关键词匹配；无匹配时返回 `知识库无相关内容`。
- `tests/` — 单元测试（unittest），运行：`python3 -m unittest discover -s tests`。
- `results/` — 各部分的文本报告（txt）。
- `screenshots/` — 各部分的效果截图（png）。

## 环境变量

- `TAVILY_API_KEY`：可选。设置后搜索工具使用 Tavily 真实 API；未设置时使用确定性降级模拟工具。
- `DASHSCOPE_API_KEY`：可选。设置后 `get_llm()` 构造 DashScope 兼容模式 ChatOpenAI（默认 `deepseek-v4.1-flash`，可用 `DASHSCOPE_MODEL` 覆盖）；未设置时使用 `ToolSelectionModel` 降级。

## 运行方式

```bash
# 安装依赖（仅一次，使用 pdm）
pdm install

# 运行单元测试
python3 -m unittest discover -s tests

# 运行各部分（输出 results/00_tools_demo.txt、01_agent_part1.txt、02_agent_part2.txt）
python3 run_tools_demo.py
python3 run_part1.py
python3 run_part2.py

# 重新生成截图
python3 gen_screenshots.py
```

## 说明

- 未配置 Key 时，LLM 与搜索工具均使用确定性降级实现（`ToolSelectionModel`、`SimulatedSearchTool`），保证结果可复现；配置 Key 后自动切换真实 API（qwen-plus / Tavily）。
- 所有可配置参数集中在 `agent4/config.py` 的全大写常量中。
