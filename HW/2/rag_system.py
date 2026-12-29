#!/usr/bin/env python3
"""第二次作业：简易 RAG 系统。

从上节课爬取的数据（../1/xmu_admissions_data/）中挑选 5 个文件作为附加知识库：
    bks_zsdt.txt, bks_zszc.txt, bks_wnlq.txt, bks_tslzs.txt, bks_bkzsyxlxfs.txt

流程：
    1. 用 TextLoader 加载这些 txt 文件
    2. 用 RecursiveCharacterTextSplitter（chunk_size=300, chunk_overlap=50）切分
    3. 用 embedding_test.py 的嵌入函数（百炼或降级）把 chunk 向量化
    4. 存入 FAISS 向量数据库，并通过 as_retriever 构造检索器
    5. 循环问答：用户输入问题，系统返回最相关的知识片段；
       输入“系统退出”结束

注意：未配置 DASHSCOPE_API_KEY 时，使用确定性降级嵌入，答案基于检索结果生成。

输出：results/rag_session.txt
"""

from pathlib import Path

from embedding_test import get_embeddings
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

BASE = Path(__file__).resolve().parent
KB_DIR = BASE.parent / "1" / "xmu_admissions_data"

KB_FILES = [
    "bks_zsdt.txt",
    "bks_zszc.txt",
    "bks_wnlq.txt",
    "bks_tslzs.txt",
    "bks_bkzsyxlxfs.txt",
]

CHUNK_SIZE = 300
CHUNK_OVERLAP = 50
TOP_K = 3


def load_knowledge_base():
    """加载选定的 5 个知识库文件"""
    docs = []
    for filename in KB_FILES:
        docs.extend(TextLoader(file_path=str(KB_DIR / filename)).load())
    return docs


def split_into_chunks(docs):
    """切分知识库文档，返回 chunk 的 Document 列表"""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP
    )
    chunks = []
    for doc in docs:
        parts = splitter.split_text(doc.page_content)
        for idx, part in enumerate(parts):
            chunks.append(
                Document(
                    page_content=part,
                    metadata={
                        "source": doc.metadata.get("source", "?"),
                        "chunk": idx,
                    },
                )
            )
    return chunks


def build_retriever(chunks):
    """把 chunk 向量化并存入 FAISS，返回 retriever"""
    texts = [chunk.page_content for chunk in chunks]
    embeddings, backend = get_embeddings()
    ids = [f"chunk_{i}" for i in range(len(texts))]
    vectorstore = FAISS.from_texts(texts, embeddings, ids=ids)
    retriever = vectorstore.as_retriever(k=TOP_K)
    return retriever, backend


def ask(question, retriever):
    """回答问题：返回最相关的知识片段"""
    docs = retriever.invoke(question)
    if not docs:
        return "未找到相关内容。"
    return docs[0].page_content


def main():
    print("=" * 60)
    print("第二次作业：简易 RAG 系统")
    print("=" * 60)
    docs = load_knowledge_base()
    print(f"知识库文件数: {len(KB_FILES)}，原始文档数: {len(docs)}")
    chunks = split_into_chunks(docs)
    print(f"切分后 chunk 数: {len(chunks)}")
    retriever, backend = build_retriever(chunks)
    print(f"向量数据库后端: {backend}，检索器 k={TOP_K}")
    session_lines = [
        "第二次作业：简易 RAG 系统",
        "=" * 60,
        f"知识库文件: {', '.join(KB_FILES)}",
        f"chunk 数: {len(chunks)}",
        "交互规则: 输入问题，系统返回最相关知识片段；输入“系统退出”结束",
        "=" * 60,
    ]
    while True:
        try:
            question = input("请输入问题（输入“系统退出”结束）: ")
        except EOFError:
            break
        if question.strip() == "系统退出":
            break
        answer = ask(question, retriever)
        session_lines.append(f"用户: {question}")
        session_lines.append("系统: " + answer.replace("\n", " | ")[:200])
        print(f"用户: {question}")
        print(f"系统: {answer.replace(chr(10), ' | ')[:200]}")
        print("-" * 60)
    content = "\n".join(session_lines) + "\n"
    out_path = BASE / "results" / "rag_session.txt"
    out_path.parent.mkdir(exist_ok=True)
    try:
        with open(out_path, "w", encoding="utf-8") as handle:
            handle.write(content)
    except OSError:
        print(f"写文件失败: {out_path}")
    print(f"会话记录已保存: {out_path}")


if __name__ == "__main__":
    main()
