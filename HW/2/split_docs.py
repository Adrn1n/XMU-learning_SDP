#!/usr/bin/env python3
"""第二次作业：文档切分策略测试。

复用 load_docs.py 加载的文档（txt, md, html, pdf, pdf带ocr），
演示多种切分接口：
    - RecursiveCharacterTextSplitter（chunk_size / chunk_overlap 可调）
    - MarkdownHeaderTextSplitter（按 Markdown 标题切分，仅对 Markdown 文件）

输出：results/split_report.txt
"""

from pathlib import Path

from langchain_text_splitters import (
    MarkdownHeaderTextSplitter,
    RecursiveCharacterTextSplitter,
)
from load_docs import load_all


def split_text_recursive(text, chunk_size=500, chunk_overlap=50):
    """按文本切分（递归策略，默认分隔符为段落/行/空格）"""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size, chunk_overlap=chunk_overlap
    )
    return splitter.split_text(text)


def split_docs_recursive(docs, chunk_size=500, chunk_overlap=50):
    """按文档集合切分（返回所有 chunk 的 Document 列表）"""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size, chunk_overlap=chunk_overlap
    )
    return splitter.split_documents(docs)


def split_md_by_header(text):
    """按 Markdown 标题切分"""
    splitter = MarkdownHeaderTextSplitter(headers_to_split_on=[("##", "##")])
    return splitter.split_text(text)


def main():
    print("=" * 60)
    print("第二次作业：文档切分策略测试")
    print("=" * 60)
    results = load_all()
    report_lines = ["LangChain 文档切分策略测试", "=" * 60]
    for name in results:
        docs = results[name]
        text = "\n\n".join(doc.page_content for doc in docs)
        report_lines.append("")
        report_lines.append(f"文件: {name} | 总字符数={len(text)}")
        chunks1 = split_text_recursive(text, chunk_size=500, chunk_overlap=50)
        report_lines.append(f"  策略1 递归(500, overlap=50): chunk数={len(chunks1)}")
        chunks2 = split_text_recursive(text, chunk_size=200, chunk_overlap=20)
        report_lines.append(f"  策略2 递归(200, overlap=20): chunk数={len(chunks2)}")
        if name.startswith("TextLoader(md)"):
            chunks4 = split_md_by_header(text)
            report_lines.append(f"  策略4 按标题: chunk数={len(chunks4)}")
        else:
            chunks4 = []
            report_lines.append("  策略4 按标题: 仅对 Markdown 文件")
        for label, chunks in [
            ("  策略1", chunks1),
            ("  策略2", chunks2),
            ("  策略4", chunks4),
        ]:
            for idx, chunk in enumerate(chunks[:3]):
                if hasattr(chunk, "page_content"):
                    chunk = chunk.page_content
                preview = chunk.replace("\n", " | ")[:80]
                report_lines.append(
                    f"{label} chunk[{idx}] ({len(chunk)} chars): {preview}"
                )
    content = "\n".join(report_lines) + "\n"
    out_path = Path(__file__).resolve().parent / "results" / "split_report.txt"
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
