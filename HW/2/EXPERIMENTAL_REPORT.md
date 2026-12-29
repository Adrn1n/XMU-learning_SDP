# Experimental Report: LangChain 文档加载 / 切分 / 嵌入 / 向量数据库 / RAG

## 目标

完成第二次作业中列出的五个部分：

1. 学习 LangChain 的各种文档加载接口，并利用测试数据（txt, md, html, pdf, pdf带ocr）测试。
2. 学习文档切分策略和切分接口，并尝试切分题目1中加载的文档。
3. 学习百炼云平台的文本嵌入（embedding）模型的接入方法，并编写测试代码，验证文本向量化效果。
4. 学习 LangChain 支持的各种向量数据库的使用方法，并挑选一种数据库，完成建库、查询、删除。
5. 从上节课爬取的网页汇总挑选 3-5 个文件作为附加知识库，构造一个简易 RAG 系统，支持用户循环提问，直到用户下达"系统退出"指令。

## 环境与依赖

**平台**：Linux (Debian 12, aarch64) / Python 3.14

**安装的关键依赖**（通过 pip 安装）：

```bash
pip install langchain langchain-community langchain-text-splitters langchain-classic \
    unstructured pypdf pymupdf rapidocr-onnxruntime faiss-cpu dashscope pillow
```

**说明**：

- `langchain-community` 已迁移到 sunset，旧版加载器（TextLoader、PyPDFLoader、BSHTMLoader 等）从 `langchain_community.document_loaders` 导入（部分会打印 DeprecationWarning）。
- Unstructured 系列加载器（UnstructuredMarkdownLoader 等）需要 spaCy 模型（en_core_web_sm）才能运行；本环境下载该模型失败，因此本报告使用本地可用加载器（TextLoader、BSHTMLLoader、PyPDFLoader、PyMuPDFLoader、以及自定义 OCR 加载器）。
- 曾提供百炼 Key（`sk-ws-...`），但调用返回 403（免费额度已用完）；因此嵌入和向量数据库测试使用确定性降级实现（FakeEmbeddings，向量维度 8），已在报告中注明。
- 截图由 PIL 渲染（终端风格：深色背景 + 等宽字体 + 纯文本），见 `gen_screenshots.py`。

## 目录结构

```text
2/
├── load_docs.py            # 文档加载接口测试
├── split_docs.py           # 文档切分策略测试
├── embedding_test.py       # 百炼文本嵌入接入测试
├── vector_db_test.py       # 向量数据库（FAISS）测试
├── rag_system.py           # RAG 问答系统
├── gen_screenshots.py      # 用结果文本生成截图
├── data/                   # 测试数据（txt, md, html, pdf, pdf带ocr）
├── results/                # 各测试的文本报告
└── screenshots/            # 各测试的效果截图
```

---

## Part 1: 文档加载接口 (load_docs.py)

### 1.1 测试文件

- `data/test.txt`：纯文本（国家教育考试违规处理办法）
- `data/test.md`：Markdown（PyTorch 多节点训练教程）
- `data/test.html`：HTML（厦门大学 2026 年招生简章）
- `data/test.pdf`：可提取文本（15 页）
- `data/test_ocr.pdf`：扫描件 PDF（无文本层，需 OCR）

### 1.2 所用加载器接口

- `TextLoader`：txt, md（按文本读取）
- `BSHTMLLoader`：html
- `PyPDFLoader`：pdf（基于 pypdf）
- `PyMuPDFLoader`：pdf（基于 PyMuPDF）
- OCR 自定义加载器（PyMuPDF 渲染 + RapidOCR）：pdf带ocr

### 1.3 测试结果

- `TextLoader(txt)`：文档数=1，总字符数=6365
- `TextLoader(md)`：文档数=1，总字符数=913
- `BSHTMLLoader(html)`：文档数=1，总字符数=3362
- `PyPDFLoader(pdf)`：文档数=15，总字符数=6393
- `PyMuPDFLoader(pdf)`：文档数=15，总字符数=6393
- OCR 自定义加载器(pdf带ocr)：文档数=2，总字符数=1579

### 1.4 扫描件 OCR 说明

`test_ocr.pdf` 是扫描件（每页无文本层）。加载方式：用 PyMuPDF 把每页渲染为图片，用 RapidOCR（onnxruntime）逐页识别，得到每页的文本后构造 `Document`。识别结果示例（第 1 页）：

```text
授权范围类型：校级审核合同
SGTYHT/24-JS-004技术服务合同
合同编号：SGFJXT00SSJS2500103
总额40%的增值税专用发票后于90个工作日内向乙方支付合同价格
...
```

### 1.5 截图

![加载效果](screenshots/01_load_docs.png)

---

## Part 2: 文档切分策略 (split_docs.py)

### 2.1 切分接口

- `RecursiveCharacterTextSplitter`（默认递归策略，分隔符为段落/行/空格；`chunk_size` / `chunk_overlap` 可调）
- `MarkdownHeaderTextSplitter`（按 Markdown 标题切分，仅对 Markdown 文件）

### 2.2 测试结果

- txt：总字符数=6365；策略1（chunk_size=500, overlap=50）chunk数=15；策略2（chunk_size=200, overlap=20）chunk数=40；按标题 chunk数=无
- md：总字符数=913；策略1 chunk数=2；策略2 chunk数=6；按标题 chunk数=4
- html：总字符数=3362；策略1 chunk数=10；策略2 chunk数=21；按标题 chunk数=无
- pdf：总字符数=6421；策略1 chunk数=18；策略2 chunk数=41；按标题 chunk数=无
- pdf带ocr：总字符数=1581；策略1 chunk数=4；策略2 chunk数=10；按标题 chunk数=无

### 2.3 说明

- 对 Markdown 文件（test.md 含 4 个 `##` 标题），`MarkdownHeaderTextSplitter` 将文本按标题切分为 4 个 chunk。
- chunk 预览见 `results/split_report.txt`。

### 2.4 截图

![切分效果](screenshots/02_split.png)

---

## Part 3: 百炼云平台文本嵌入 (embedding_test.py)

### 3.1 接入方式

- 方式1：直接调用 DashScope SDK（`from dashscope import TextEmbedding`），模型 `text-embedding-v2`。
- 方式2：通过 langchain（`langchain_community.embeddings.DashScopeEmbeddings`）。

### 3.2 输入文本

```text
国家教育考试违规处理办法
厦门大学是一所综合性研究型大学
LangChain 文档加载接口测试
```

### 3.3 结果

**实际测试**：提供了 Key（前缀 `sk-ws-`，长度 116），已验证格式；但调用百炼接口返回 403（`AllocationQuota.FreeTierOnly`，免费额度已用完）。官方文档显示，北京地域文本向量模型（`qwen3.7-text-embedding`、`qwen3.7-text-embedding-flash`、`text-embedding-v4` 等）仍有新人免费额度（100 万 Token，90 天有效），但本 Key 属于账户配额已耗尽，因此这些模型同样返回 403。

脚本检测到 Key 不可用后自动降级，报告中输出：

```text
API Key: 已配置（长度=116）
模型: text-embedding-v2（Key 不可用：可能配额不足）
向量维度: 8（FakeEmbeddings 降级）
向量值: [0.0, 0.0, ...]（降级）
```

> 配置 `DASHSCOPE_API_KEY` 并确保额度可用后重新运行 `python3 embedding_test.py`，即可输出真实向量维度与向量值。

### 3.4 截图

![嵌入测试](screenshots/03_embedding.png)

---

## Part 4: 向量数据库（FAISS）测试 (vector_db_test.py)

### 4.1 选定的数据库：FAISS

通过 `langchain_community.vectorstores.FAISS` 使用 FAISS 向量数据库。

### 4.2 测试步骤

1. 从 `load_docs.py` 加载全部文档并展平（35 个文档）。
2. 建库：`FAISS.from_documents(docs, embeddings, ids=...)`（保留 source/page 等 metadata），向量数 = 35。
3. 查询：`similarity_search("国家教育考试违规处理办法", k=3)`，返回 3 个文档。
4. 删除：删除全部 id，剩余向量数 = 0。

### 4.3 结果

```text
向量数据库后端: FakeEmbeddings(降级)
建库文档数: 35
建库完成: FAISS, 向量数=35
向量维度: 8
查询: 国家教育考试违规处理办法 -> 返回 3 个文档
  结果[0]: source=/workspace/2/data/test.pdf 内容开头: 3．违反本办法规定的处理程序的。 | ...
删除全部后: 剩余向量数=0
```

### 4.4 截图

![向量数据库测试](screenshots/04_vector_db.png)

---

## Part 5: 简易 RAG 系统 (rag_system.py)

### 5.1 附加知识库

从上节课爬取的数据（`../1/xmu_admissions_data/`）中挑选 5 个文件：

```text
bks_zsdt.txt, bks_zszc.txt, bks_wnlq.txt, bks_tslzs.txt, bks_bkzsyxlxfs.txt
```

### 5.2 流程

1. `TextLoader` 加载这 5 个 txt 文件（原始文档数 = 5）。
2. `RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50)` 切分，得到 26 个 chunk。
3. 用 embedding_test.py 的嵌入函数（百炼或降级）将 chunk 向量化。
4. 存入 FAISS，并通过 `as_retriever(k=3)` 构造检索器。
5. 循环问答：输入问题，系统返回最相关的知识片段；输入"系统退出"结束。

### 5.3 交互示例（results/rag_session.txt）

```text
用户: 厦大在哪里
系统: 西班牙语 | 外国语言文学类+会计学/财务管理 | ...（最相关知识片段）
用户: 招生简章内容
系统: 所在位置： | 首页 | > | 本科生 | ...（最相关知识片段）
用户: 系统退出
```

> 说明：未配置 LLM API Key，因此 RAG 的"答案"为检索到的最相关知识片段（检索式回答），而非由大模型生成。

### 5.4 截图

![RAG 系统](screenshots/05_rag_session.png)

---

## 输出文件

```text
2/results/
├── load_docs.txt          # 文档加载接口测试结果
├── split_report.txt       # 切分策略测试报告
├── embedding_report.txt   # 百炼嵌入接入测试报告
├── vector_db_report.txt   # FAISS 向量数据库测试报告
└── rag_session.txt        # RAG 问答会话记录
2/screenshots/
├── 01_load_docs.png
├── 02_split.png
├── 03_embedding.png
├── 04_vector_db.png
└── 05_rag_session.png
```

---

## 已知限制

1. Unstructured 系列加载器（UnstructuredMarkdownLoader 等）因缺少 spaCy 模型（en_core_web_sm）无法在本环境运行；如需使用，请先安装该模型。
2. 百炼 API Key 已提供但不可用（免费额度已用完，API 返回 403），嵌入与 RAG 的向量化使用 FakeEmbeddings 降级；配置 Key 且额度可用后可重新运行 `embedding_test.py` 和 `vector_db_test.py`。
3. RAG 系统未配置 LLM，答案为检索结果的最相关片段；如需大模型生成，需配置 `DASHSCOPE_API_KEY` 或 `OPENAI_API_KEY`。

---

## 架构总览

```mermaid
flowchart LR
    A[测试数据 txt / md / html / pdf / pdf带ocr] --> B[load_docs.py 加载]
    B --> C[split_docs.py 切分]
    C --> D[embedding_test.py 向量化]
    D --> E[vector_db_test.py FAISS 建库/查询/删除]
    F[附加知识库 5 个文件] --> G[rag_system.py 切分 + 检索]
```
