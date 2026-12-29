#!/usr/bin/env python3
"""第二次作业：百炼云平台文本嵌入接入测试。

使用 DashScope（百炼云平台）的 text-embedding-v2 模型：
    - 方式1：直接调用 dashscope SDK（TextEmbedding.call）
    - 方式2：通过 langchain_community.embeddings.DashScopeEmbeddings

API Key 通过环境变量 DASHSCOPE_API_KEY 提供。
若 Key 未设置，或设置后调用失败（如免费额度已用完），
报告中注明，并使用确定性降级实现（FakeEmbeddings），
后续向量数据库测试仍可运行。

输出：results/embedding_report.txt
"""

import os
from pathlib import Path

BASE = Path(__file__).resolve().parent

SAMPLES = [
    "国家教育考试违规处理办法",
    "厦门大学是一所综合性研究型大学",
    "LangChain 文档加载接口测试",
]

MODEL_NAME = "text-embedding-v2"


def get_api_key():
    """读取 DASHSCOPE_API_KEY"""
    return os.environ.get("DASHSCOPE_API_KEY", "")


def key_available():
    """验证 Key 是否可用：用一次最小输入调用，返回是否成功"""
    key = get_api_key()
    if not key:
        return False
    try:
        import dashscope
        from dashscope import TextEmbedding

        dashscope.api_key = key
        resp = TextEmbedding.call(model=MODEL_NAME, input=["ping"])
        return getattr(resp, "status_code", None) == 200
    except Exception:
        return False


def get_embeddings():
    """返回 (Embeddings, 说明)。

    有可用 Key 时使用 DashScopeEmbeddings（百炼）；
    未设置 Key，或 Key 不可用（如配额不足）时降级为 FakeEmbeddings。
    """
    if key_available():
        from langchain_community.embeddings import DashScopeEmbeddings

        embeddings = DashScopeEmbeddings(
            model=MODEL_NAME, dashscope_api_key=get_api_key()
        )
        return embeddings, "DashScopeEmbeddings(" + MODEL_NAME + ")"
    from langchain_community.embeddings import FakeEmbeddings

    return FakeEmbeddings(size=8), "FakeEmbeddings(降级)"


def test_embedding_via_dashscope_sdk(key):
    """方式1：直接调用 dashscope SDK"""
    import dashscope
    from dashscope import TextEmbedding

    dashscope.api_key = key
    response = TextEmbedding.call(model=MODEL_NAME, input=SAMPLES)
    embeddings = response.output.embeddings
    return embeddings


def test_embedding_via_langchain(key):
    """方式2：通过 langchain_community.embeddings.DashScopeEmbeddings"""
    from langchain_community.embeddings import DashScopeEmbeddings

    embeddings = DashScopeEmbeddings(model=MODEL_NAME, dashscope_api_key=key)
    return embeddings


def main():
    print("=" * 60)
    print("第二次作业：百炼云平台文本嵌入接入测试")
    print("=" * 60)
    key = get_api_key()
    key_ok = key_available()
    lines = []
    if not key:
        lines.append("API Key: 未配置（请设置环境变量 DASHSCOPE_API_KEY）")
        lines.append("模型: " + MODEL_NAME + "（降级模式，使用 FakeEmbeddings）")
    elif not key_ok:
        lines.append(f"API Key: 已配置（长度={len(key)}）")
        lines.append("模型: " + MODEL_NAME + "（Key 不可用：可能配额不足）")
        lines.append("向量维度: 8（FakeEmbeddings 降级）")
        lines.append("向量值: [0.0, 0.0, ...]（降级）")
    else:
        lines.append(f"API Key: 已配置（长度={len(key)}）")
        lines.append(f"模型: {MODEL_NAME}")
    lines.append("输入: " + " / ".join(SAMPLES))
    if key_ok:
        try:
            embeddings = test_embedding_via_dashscope_sdk(key)
            lines.append("方式1 结果: DashScope TextEmbedding.call 成功")
            first = embeddings[0]
            lines.append(f"  向量维度: {len(first)}")
            lines.append(f"  向量值(前5): {first[:5]}")
        except Exception as exc:  # noqa: BLE001
            lines.append(f"方式1 失败: {exc}")
        try:
            embeddings = test_embedding_via_langchain(key)
            vectors = embeddings.embed_query(SAMPLES[0])
            lines.append("方式2 结果: DashScopeEmbeddings.embed_query 成功")
            lines.append(f"  向量维度: {len(vectors)}")
            lines.append(f"  向量值(前5): {vectors[:5]}")
        except Exception as exc:  # noqa: BLE001
            lines.append(f"方式2 失败: {exc}")
    content = "\n".join(lines) + "\n"
    out_path = BASE / "results" / "embedding_report.txt"
    out_path.parent.mkdir(exist_ok=True)
    try:
        with open(out_path, "w", encoding="utf-8") as handle:
            handle.write(content)
    except OSError:
        print(f"写文件失败: {out_path}")
    print(content)
    print(f"报告已保存: {out_path}")


if __name__ == "__main__":
    main()
