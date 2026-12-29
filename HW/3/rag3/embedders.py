"""向量化模块。

优先接入百炼云平台（DashScope）文本嵌入模型 text-embedding-v2；
未配置 DASHSCOPE_API_KEY，或调用失败时，降级为确定性嵌入
(DeterministicFakeEmbedding，按文本哈希生成固定向量，保证可复现)。
"""

import os

from langchain_core.embeddings import DeterministicFakeEmbedding, Embeddings

from rag3 import config


def get_api_key() -> str:
    """读取 DASHSCOPE_API_KEY（未设置返回空串）。"""
    return os.environ.get("DASHSCOPE_API_KEY", "")


def key_available() -> bool:
    """检查 Key 是否可用：做一次最小输入调用。"""
    key = get_api_key()
    if not key:
        return False
    try:
        import dashscope
        from dashscope import TextEmbedding

        dashscope.api_key = key
        resp = TextEmbedding.call(model=config.EMBEDDING_MODEL, input=["ping"])
        return getattr(resp, "status_code", None) == 200
    except Exception:
        return False


def get_embeddings() -> tuple[Embeddings, str]:
    """返回 (Embeddings, 后端说明)。"""
    if key_available():
        from langchain_community.embeddings import DashScopeEmbeddings

        embeddings = DashScopeEmbeddings(
            model=config.EMBEDDING_MODEL, dashscope_api_key=get_api_key()
        )
        return embeddings, f"DashScopeEmbeddings({config.EMBEDDING_MODEL})"
    embeddings = DeterministicFakeEmbedding(size=config.EMBEDDING_SIZE)
    return embeddings, f"DeterministicFakeEmbedding(size={config.EMBEDDING_SIZE}, 降级)"


def embed_texts(texts: list[str]) -> tuple[list[list[float]], str]:
    """将多个文本向量化，返回 (向量列表, 后端说明)。"""
    embeddings, backend = get_embeddings()
    vectors = embeddings.embed_documents(list(texts))
    return vectors, backend
