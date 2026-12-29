# 第三次作业实验报告：大模型应用开发03 作业（厦门大学招生问答 RAG）

## 目标

完成"大模型应用开发03 作业"中的两个部分：

1. 基于 LangChain 实现最简厦门大学招生问答 RAG，包括数据清洗、切片、向量化、大模型接入和问答系统构建；构建完成后，测试提问，并将测试结果截图保存。
2. 对第 1 部分的 RAG 系统进行优化，增加检索重排序和多轮对话机制，测试优化后的效果，并与优化前的系统效果进行对比；测试结果截图保存。

## 环境与依赖

**平台**：Linux (Debian 12, aarch64) / Python 3.14

**关键依赖**（`pyproject.toml` + `pdm install` 安装）：

```bash
langchain>=1.0
langchain-community>=0.4
langchain-text-splitters>=1.0
faiss-cpu>=1.7
pillow>=10.0
dashscope>=2.0
```

**说明**：

- 未配置 `DASHSCOPE_API_KEY` 时，Embedding 与大模型均使用确定性降级实现（`DeterministicFakeEmbedding`、`RuleBasedLLM`），保证结果可复现；配置 Key 后自动切换到百炼真实 API（`text-embedding-v2` / `qwen-plus`）。
- 截图由 PIL 渲染（终端风格：深色背景 + 等宽字体 + 纯文本），见 `gen_screenshots.py`。

## 目录结构

```text
3/
├── AGENTS.md              # 结构与职责说明
├── EXPERIMENTAL_REPORT.md # 本报告
├── pyproject.toml
├── data/                  # 原始爬取的厦大招生页面 txt（30 个）
├── rag3/                  # 代码包（config / cleaners / chunkers / embedders /
│                         #   vectorstores / rerankers / chat_models / rag / pipeline / report）
├── tests/                 # unittest 单元测试
├── clean_data.py          # 清洗入口
├── chunk_data.py          # 切片入口
├── embed_data.py          # 向量化入口
├── build_index.py         # 向量库构建入口
├── base_rag.py            # 基础 RAG 问答
├── optimized_rag.py       # 优化 RAG（重排序 + 多轮对话）
├── gen_screenshots.py     # 截图渲染
├── results/               # 各阶段文本报告（txt）
└── screenshots/           # 各阶段效果截图（png）
```

---

## Part 1: 数据清洗 (clean_data.py)

### 1.1 清洗规则

- 丢弃 `URL:` / `标题:` / `爬取时间:` 头；
- 丢弃分隔线（全为 `-`、`=`、`~`、`*`、`_` 组成）；
- 丢弃导航 junk（`首页`、`上页`、`下页`、`尾页` 等词与纯数字分页点）。

### 1.2 测试结果

| 指标 | 值 |
|---|---|
| 源文件数 | 30 |
| 清洗后文档数 | 30 |
| 总字符数（原始） | 14256 |
| 总字符数（清洗后） | 7258 |
| 删除的行数 | 462 |

### 1.3 截图

![数据清洗](screenshots/01_cleaning.png)

---

## Part 2: 切片 (chunk_data.py)

### 2.1 切分配置

`RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=50)`（config.CHUNK_SIZE / config.CHUNK_OVERLAP）。

### 2.2 测试结果

| 指标 | 值 |
|---|---|
| 源文档数 | 30 |
| 切分后 chunk 数 | 39 |
| chunk 大小 | min=19, max=399, avg=194 |

### 2.3 截图

![切片](screenshots/02_chunking.png)

---

## Part 3: 向量化 (embed_data.py)

### 3.1 后端

未配置 `DASHSCOPE_API_KEY`，使用确定性降级嵌入：`DeterministicFakeEmbedding(size=8)`。

### 3.2 测试结果

| 指标 | 值 |
|---|---|
| chunk 数 | 39 |
| 后端 | DeterministicFakeEmbedding(size=8, 降级) |
| 向量维度 | 8 |
| 确定性检查（同一文本两次向量化） | 通过 |

### 3.3 截图

![向量化](screenshots/03_embedding.png)

---

## Part 4: 向量数据库（FAISS）(build_index.py)

### 4.1 测试结果

| 指标 | 值 |
|---|---|
| chunk 数 | 39 |
| 向量库类型 | FAISS |
| 后端 | DeterministicFakeEmbedding(size=8, 降级) |

### 4.2 示例问题检索

- 查询“什么是厦门大学？”：返回 3 个最相关 chunk（来源：`bks_tslzs_wylbss.txt`、`info_2211_30011.txt`、`bks_tslzs_ysl.txt` 等）。
- 查询“厦门大学有哪些校区？”：返回 3 个最相关 chunk（来源：`bks_bkzsyxlxfs.txt`、`zsxc_lxfs.txt`、`zsxc_xszbap.txt` 等）。

### 4.3 截图

![向量数据库](screenshots/04_vectorstore.png)

---

## Part 5: 基础 RAG（测试提问）

### 5.1 测试提问

从 `config.BASE_RAG_TEST_QUERIES` 选取 4 个问题：

1. 什么是厦门大学？
2. 厦门大学有哪些校区？
3. 招生政策有哪些？
4. 本科专业有哪些？

### 5.2 结果概要

每个问题独立检索一次（Top-K=3），系统依据最相关知识片段拼接答案（降级大模型 `RuleBasedLLM`）。对话与答案见 `results/05_base_rag.txt`。

### 5.3 截图

![基础 RAG](screenshots/05_base_rag.png)

---

## Part 6: 优化 RAG（检索重排序 + 多轮对话）

### 6.1 优化内容

- 检索重排序：`ScoreReranker` 按 query 与文档内容的余弦相似度降序排列，取 Top-K=3（`config.RERANK_TOP_K`）。
- 多轮对话：维护历史消息（Human/AI 交替），后续问题携带历史进入大模型消息列表（`chat_models.build_messages`）。

### 6.2 测试流程

使用 `config.OPTIMIZED_TURNS` 中的 3 个问题（同一对话）：

1. 什么是厦门大学？
2. 它有哪些优势？
3. 请总结第一轮对话中的优势。

### 6.3 重排序效果

每轮输出“重排序前”（retriever 返回的顺序）与“重排序后”（重排序后的顺序）：

- 第 1 轮：重排序前 `bks_tslzs_wylbss.txt, info_2211_30011.txt, bks_tslzs_ysl.txt`；重排序后 `bks_tslzs_wylbss.txt, bks_tslzs_ysl.txt, info_2211_30011.txt`（顺序变化）。
- 第 2 轮：两者的顺序一致。
- 第 3 轮：重排序前 `bks_tslzs_wylbss.txt, bks_bkzsyxlxfs.txt, bks_tslzs_ysl.txt`；重排序后 `bks_tslzs_ysl.txt, bks_bkzsyxlxfs.txt, bks_tslzs_wylbss.txt`（顺序变化）。

多轮对话历史消息数随轮次增长：2 → 4 → 6。

### 6.4 与优化前的效果对比

- 基础 RAG（Part 5）：每个问题只看当前检索结果，无对话记忆。
- 优化 RAG（Part 6）：同一问题下，重排序会改变 Top-K 文档的排列顺序；多轮对话会把历史消息（含上一轮的问答）传入后续问题，使后续回答可依赖前面的对话上下文。
- 完整对话与重排序前后列表见 `results/06_optimized_rag.txt`。

### 6.5 截图

![优化 RAG](screenshots/06_optimized_rag.png)

---

## 单元测试

运行 `python3 -m unittest discover -s tests`，共 19 个测试，全部通过：

```text
Ran 19 tests in 0.306s
OK
```

覆盖模块：cleaners、chunkers、embedders、vectorstores、rerankers、chat_models、rag。

## 已知限制

- 未配置 `DASHSCOPE_API_KEY`，Embedding 与大模型使用确定性降级实现，因此检索排序结果受降级嵌入影响，与真实百炼 API 下可能不同；配置 Key 后自动切换真实 API。
- 降级大模型（`RuleBasedLLM`）依据检索上下文生成答案，不调用真实大模型。
