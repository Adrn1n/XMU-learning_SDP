# 第二次作业：LangChain 文档加载 / 切分 / 嵌入 / 向量数据库 / RAG

## 项目结构说明

```text
2/
├── AGENTS.md                  # 本说明文档：结构、职责说明
├── EXPERIMENTAL_REPORT.md     # 实验报告：分部分的测试结果与截图引用
├── 02 作业.docx                # 作业说明（已提供）
├── langchain 怎么通过OCR加载图片格式的pdf.docx   # OCR 加载方式参考（已提供）
├── 02_data.zip                 # 原始测试数据（已提供）
├── data/                       # 解压后的测试数据（txt, md, html, pdf, pdf带ocr）
├── load_docs.py                # 文档加载接口测试（txt, md, html, pdf, pdf带OCR）
├── split_docs.py               # 文档切分策略测试
├── embedding_test.py           # 百炼云平台文本嵌入接入测试
├── vector_db_test.py           # 向量数据库（FAISS）建库 / 查询 / 删除测试
├── rag_system.py               # 基于附加知识库的 RAG 问答系统（支持"系统退出"）
├── gen_screenshots.py          # 用结果文本渲染为截图（Noto Sans Mono CJK SC 字体）
├── assets/fonts/               # 截图用中文字体（NotoSansCJK-*.ttc，已 gitignore，本地可用）
├── results/                    # 各测试的文本结果（txt）
└── screenshots/                # 各测试的效果截图（png）
```

## 各文件职责

- `AGENTS.md` — 本说明：解释目录结构、每个文件的用途。
- `load_docs.py` — 用 LangChain 各类加载器加载 `data/` 下的 txt/md/html/pdf/pdf带ocr 文件。
- `split_docs.py` — 复用 `load_docs.py` 加载的文档，演示多种切分策略。
- `embedding_test.py` — 接入百炼云平台（DashScope）文本嵌入模型，验证向量化效果。
- `vector_db_test.py` — 挑选 FAISS 向量数据库，演示建库、查询、删除。
- `rag_system.py` — 从 `../1/xmu_admissions_data/` 挑选 5 个文件作为知识库，构造 RAG 问答系统。
- `gen_screenshots.py` — 读取 `results/` 下的文本结果，渲染为 `screenshots/` 下的 PNG。
- `assets/fonts/` — 截图用中文字体 NotoSansCJK（取自 Debian fonts-noto-cjk 包的同名 .ttc，已加入 .gitignore；缺失时脚本会回退到系统字体）。
- `data/` — 测试数据（从 `02_data.zip` 解压；其中 `test_ocr.pdf` 为扫描件，需 OCR）。
- `results/` — 各脚本的输出报告（纯文本，便于检查与截图）。
- `screenshots/` — 效果截图（加载 / 切分 / 嵌入 / 向量库 / RAG）。

## 环境变量

- `DASHSCOPE_API_KEY`：百炼云平台 API Key（可选；未设置时相应测试使用确定性降级实现，并会在报告中注明）。

## 运行方式

```bash
# 安装依赖（仅一次）
pip install langchain langchain-community langchain-text-splitters langchain-classic \
    pymupdf rapidocr-onnxruntime faiss-cpu dashscope pillow

# 运行各测试
python3 load_docs.py
python3 split_docs.py
python3 embedding_test.py
python3 vector_db_test.py
printf '问题示例\n系统退出\n' | python3 rag_system.py

# 重新生成截图
python3 gen_screenshots.py
```
