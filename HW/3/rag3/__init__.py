"""第三次作业（大模型应用开发03 作业）RAG 项目包。

各子模块职责：
- config: 路径与超参数（全大写常量，集中管理，避免写死）
- cleaners: 数据清洗（去爬取元信息头、分页导航 junk）
- chunkers: 切片（RecursiveCharacterTextSplitter）
- embedders: 向量化（百炼 DashScopeEmbeddings；未配置 Key 时降级）
- vectorstores: FAISS 向量库与检索器
- rerankers: 检索结果重排序（基于余弦相似度）
- chat_models: 大模型接入（DashScope；未配置 Key 时降级）
- rag: 基础 RAG 与优化 RAG（重排序 + 多轮对话）
"""
