# 第三次作业（大模型应用开发03 作业）说明

本目录是第三次作业（大模型应用开发03 作业）的完整交付物：
基于 LangChain 实现最简厦门大学招生问答 RAG，并对其进行优化
（检索重排序 + 多轮对话机制）。

## 项目结构说明

```text
3/
├── AGENTS.md              # 本说明：结构、职责说明
├── EXPERIMENTAL_REPORT.md # 实验报告：分部分的测试结果与截图引用
├── pyproject.toml         # pdm 项目配置（依赖：langchain 等）
├── data/                  # 原始爬取的厦大招生页面 txt（来自 ../1/xmu_admissions_data）
├── rag3/                  # RAG 代码包（模块化，职责单一）
│   ├── config.py          # 路径与超参数（全大写常量，集中管理，避免写死）
│   ├── cleaners.py        # 数据清洗（去 URL/标题/爬取时间 头、分隔线、分页导航 junk）
│   ├── chunkers.py        # 切片（RecursiveCharacterTextSplitter，可调 chunk_size/chunk_overlap）
│   ├── embedders.py       # 向量化（百炼 DashScopeEmbeddings；未配置 Key 时降级）
│   ├── vectorstores.py    # FAISS 向量库构建与检索器
│   ├── rerankers.py       # 重排序（基于余弦相似度，ScoreReranker）
│   ├── chat_models.py     # 大模型接入（DashScope；未配置 Key 时降级）
│   ├── rag.py             # 基础 RAG（BaseRAG）与优化 RAG（OptimizedRAG，支持多轮对话）
│   ├── pipeline.py        # 流水线构建（clean -> split -> embed -> FAISS -> retriever）
│   └── report.py          # 轻量报告输出（results/ 下的 txt）
├── tests/                 # unittest 单元测试（test_cleaners / test_chunkers / test_embedders /
│                           # test_vectorstores / test_rerankers / test_chat_models / test_rag）
├── clean_data.py          # 清洗入口 -> results/01_cleaning.txt
├── chunk_data.py          # 切片入口 -> results/02_chunking.txt
├── embed_data.py          # 向量化入口 -> results/03_embedding.txt
├── build_index.py         # 向量库构建入口 -> results/04_vectorstore.txt
├── base_rag.py            # 基础 RAG 问答（测试提问）-> results/05_base_rag.txt
├── optimized_rag.py       # 优化 RAG（重排序 + 多轮对话）-> results/06_optimized_rag.txt
├── gen_screenshots.py     # 用 results/ 文本渲染为 screenshots/ 下的 PNG
├── results/               # 各阶段的文本报告（txt）
└── screenshots/           # 各阶段的效果截图（png）
```

## 各文件职责

- `AGENTS.md` — 本说明：解释目录结构、每个文件的用途。
- `EXPERIMENTAL_REPORT.md` — 实验报告：分部分的测试结果、截图引用与结论。
- `pyproject.toml` — pdm 项目配置与依赖。
- `data/` — 原始爬取的厦大招生页面 txt（30 个页面；`rag_knowledge_base.txt` 为已合并文件，被跳过）。
- `rag3/config.py` — 全部路径与超参数（全大写常量）。
- `rag3/cleaners.py` — 清洗：丢弃 `URL:`/`标题:`/`爬取时间:` 头、分隔线、分页导航 junk（首页/上页/下页/尾页/纯数字）。
- `rag3/chunkers.py` — 切分：`RecursiveCharacterTextSplitter`（`CHUNK_SIZE=400`, `CHUNK_OVERLAP=50`）；`to_documents()` 将 `CleanedDoc` 转为 LangChain `Document`。
- `rag3/embedders.py` — 向量化：`get_embeddings()` 在配置 Key 时用 DashScopeEmbeddings，否则用 `DeterministicFakeEmbedding`（确定性，可复现）。
- `rag3/vectorstores.py` — FAISS 向量库构建（支持传入 metadatas）、`make_retriever`、`retrieve_docs`。
- `rag3/rerankers.py` — 重排序：`ScoreReranker.rerank()` 按 query 与文档内容的余弦相似度降序排列。
- `rag3/chat_models.py` — 大模型接入：`get_llm()`（配置 Key 时返回 DashScopeLLM），`RuleBasedLLM` 为降级实现；`build_messages()` 构造 System + 历史 + 当前问题。
- `rag3/rag.py` — `BaseRAG`（单轮问答）与 `OptimizedRAG`（检索 -> 重排序 -> 多轮对话记忆 -> 作答）。
- `rag3/pipeline.py` — `build_retriever()`：clean -> split -> embed -> FAISS -> retriever，供两个 RAG 入口复用。
- `rag3/report.py` — `write_report()`：将多行文本写入 `results/`。
- `tests/` — 单元测试（unittest），运行：`python3 -m unittest discover -s tests`。
- `clean_data.py` / `chunk_data.py` / `embed_data.py` / `build_index.py` / `base_rag.py` / `optimized_rag.py` — 各阶段入口脚本（薄层，逻辑在 `rag3/`）。
- `gen_screenshots.py` — 读取 `results/` 下的 txt，渲染为 `screenshots/` 下的 PNG（终端风格：深色背景 + 等宽字体）。

## 环境变量

- `DASHSCOPE_API_KEY`：可选。设置后向量化使用百炼 `text-embedding-v2`，大模型接入使用 DashScope（qwen-plus）；未设置时使用确定性降级实现，报告中注明。

## 运行方式

```bash
# 安装依赖（仅一次，使用 pdm）
pdm install

# 运行单元测试
python3 -m unittest discover -s tests

# 运行各阶段
python3 clean_data.py
python3 chunk_data.py
python3 embed_data.py
python3 build_index.py
python3 base_rag.py
python3 optimized_rag.py

# 重新生成截图
python3 gen_screenshots.py
```

## 说明

- 未配置 Key 时，Embedding 与大模型均使用确定性降级实现（`DeterministicFakeEmbedding`、`RuleBasedLLM`），保证结果可复现；配置 Key 后自动切换到百炼真实 API。
- 所有可配置参数集中在 `rag3/config.py` 的全大写常量中。
