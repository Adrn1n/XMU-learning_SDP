"""切片模块。

使用 LangChain 的 RecursiveCharacterTextSplitter 对清洗后的文档文本切分，
可通过 config.CHUNK_SIZE / config.CHUNK_OVERLAP 调整。
"""

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from rag3 import config
from rag3.cleaners import CleanedDoc


def to_documents(cleaned_docs: list[CleanedDoc]) -> list[Document]:
    """将 CleanedDoc 列表转换为 LangChain Document（供切分使用）。"""
    return [
        Document(
            page_content=cleaned.text,
            metadata={"source": cleaned.source, "title": cleaned.title},
        )
        for cleaned in cleaned_docs
    ]


def _get_splitter() -> RecursiveCharacterTextSplitter:
    """构造切分器（每次新建，保证使用最新配置）。"""
    return RecursiveCharacterTextSplitter(
        chunk_size=config.CHUNK_SIZE, chunk_overlap=config.CHUNK_OVERLAP
    )


def split_text(text: str) -> list[str]:
    """将文本切分为多个 chunk（字符串列表）。"""
    return _get_splitter().split_text(text)


def split_documents(docs: list[Document]) -> list[Document]:
    """将 Document 列表切分为 chunk，并补充 source/chunk 元数据。"""
    splitter = _get_splitter()
    chunks: list[Document] = []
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
