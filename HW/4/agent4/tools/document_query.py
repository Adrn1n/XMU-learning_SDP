"""DocumentQueryTool：读取本地 knowledge.txt，按关键词检索文档片段。"""

import re
from pathlib import Path

from langchain_core.tools import ArgsSchema, BaseTool
from pydantic import BaseModel, Field

from agent4 import config

# 停用词：查询中不再作为关键词的词
_STOPWORDS = {
    "的",
    "了",
    "是",
    "和",
    "与",
    "有",
    "在",
    "这",
    "那",
    "它",
    "什么",
    "如何",
    "请",
    "查询",
    "吗",
    "呢",
    "都",
    "也",
    "一",
    "个",
}


def extract_keywords(query: str) -> list[str]:
    """从 query 中提取关键词（保留字母/数字 token 与至少 2 个 CJK 字符的片段）。"""
    tokens = re.findall(r"[A-Za-z0-9_]+", query) + re.findall(
        r"[\u4e00-\u9fff]{2,}", query
    )
    return [token for token in tokens if token not in _STOPWORDS and len(token) >= 2]


def load_blocks(path: Path) -> list[str]:
    """读取知识文件，按空行切分为若干文档片段（块）。"""
    text = path.read_text(encoding="utf-8")
    return [block.strip() for block in text.split("\n\n") if block.strip()]


class DocumentQueryInput(BaseModel):
    """DocumentQueryTool 入参：query（关键词查询）。"""

    query: str = Field(description="关键词查询")


class DocumentQueryTool(BaseTool):
    """DocumentQueryTool：读取本地知识库，根据 query 中的关键词返回匹配的文本片段。"""

    name: str = "document_query"
    description: str = (
        "读取本地知识库（knowledge.txt），根据 query 中的关键词返回匹配的文本片段"
    )
    args_schema: ArgsSchema | None = DocumentQueryInput
    knowledge_file: Path = config.KNOWLEDGE_FILE

    def _run(self, query: str) -> str:
        blocks = load_blocks(self.knowledge_file)
        keywords = extract_keywords(query)
        matched = [
            block for block in blocks if any(keyword in block for keyword in keywords)
        ]
        if not matched:
            return "知识库无相关内容"
        return "\n\n".join(matched)
