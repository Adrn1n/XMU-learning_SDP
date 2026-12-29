#!/usr/bin/env python3
"""第二次作业：LangChain 文档加载接口测试。

测试文件（data/ 下）：
    test.txt      - 纯文本
    test.md      - Markdown 文本
    test.html     - HTML 网页
    test.pdf      - 可提取文本的 PDF（15 页）
    test_ocr.pdf  - 扫描件 PDF（无文本层，需 OCR）

所用加载器接口：
    TextLoader      - txt / md（按文本读取）
    BSHTMLLoader    - html
    PyPDFLoader    - pdf（基于 pypdf）
    PyMuPDFLoader  - pdf（基于 PyMuPDF）
    OCR 自定义加载器 - pdf 扫描件（PyMuPDF 渲染页面为图片 + RapidOCR 识别）
"""

from pathlib import Path

from langchain_community.document_loaders import (
    BSHTMLLoader,
    PyMuPDFLoader,
    PyPDFLoader,
    TextLoader,
)
from langchain_core.documents import Document

BASE = Path(__file__).resolve().parent
DATA_DIR = BASE / "data"


def ocr_pdf_to_documents(path, dpi=150):
    """扫描件 PDF：用 PyMuPDF 渲染页面为图片，用 RapidOCR 识别，生成 Document。"""
    import numpy as np
    import pymupdf
    from rapidocr_onnxruntime import RapidOCR

    ocr = RapidOCR()
    doc = pymupdf.open(str(path))
    total = len(doc)
    documents = []
    for i in range(total):
        page = doc[i]
        pix = page.get_pixmap(dpi=dpi)
        img = pix.pil_image()
        arr = np.array(img)
        results, _ = ocr(arr)
        lines = []
        if results:
            for item in results:
                lines.append(item[1])
        text = "\n".join(lines).strip()
        metadata = {"source": str(path), "page": i + 1, "total_pages": total}
        documents.append(Document(page_content=text, metadata=metadata))
    return documents


def load_txt():
    """txt -> TextLoader"""
    return TextLoader(file_path=str(DATA_DIR / "test.txt")).load()


def load_md():
    """md -> TextLoader（md 是文本，按文本读取）"""
    return TextLoader(file_path=str(DATA_DIR / "test.md")).load()


def load_html():
    """html -> BSHTMLLoader"""
    return BSHTMLLoader(file_path=str(DATA_DIR / "test.html")).load()


def load_pdf_pypdf():
    """pdf -> PyPDFLoader（基于 pypdf，可提取文本层的 PDF）"""
    return PyPDFLoader(file_path=str(DATA_DIR / "test.pdf")).load()


def load_pdf_pymupdf():
    """pdf -> PyMuPDFLoader（基于 PyMuPDF，与 PyPDFLoader 互为接口）"""
    return PyMuPDFLoader(file_path=str(DATA_DIR / "test.pdf")).load()


def load_pdf_ocr():
    """pdf(扫描件) -> 自定义 OCR 加载器"""
    return ocr_pdf_to_documents(DATA_DIR / "test_ocr.pdf")


def load_all():
    """返回 {接口名: [Document]}"""
    return {
        "TextLoader(txt)": load_txt(),
        "TextLoader(md)": load_md(),
        "BSHTMLLoader(html)": load_html(),
        "PyPDFLoader(pdf)": load_pdf_pypdf(),
        "PyMuPDFLoader(pdf)": load_pdf_pymupdf(),
        "OCR自定义加载器(pdf带ocr)": load_pdf_ocr(),
    }


def describe_loader(name, docs):
    """生成一行描述：接口 / 文档数 / 总字符数"""
    total_chars = sum(len(doc.page_content) for doc in docs)
    return f"{name} | 文档数={len(docs)} | 总字符数={total_chars}"


def write_report(content):
    """将文本写入 results/load_docs.txt"""
    out_dir = BASE / "results"
    out_dir.mkdir(exist_ok=True)
    path = out_dir / "load_docs.txt"
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(content)
    except OSError:
        print(f"写文件失败: {path}")
    return path


def main():
    print("=" * 60)
    print("第二次作业：LangChain 文档加载接口测试")
    print("=" * 60)
    results = load_all()
    lines = [describe_loader(name, results[name]) for name in results]
    for line in lines:
        print(line)
    parts = ["LangChain 文档加载接口测试", "=" * 60]
    for line in lines:
        parts.append(line)
    parts.append("")
    parts.append("各文件级明细：")
    for name, docs in results.items():
        parts.append("")
        parts.append(f"[{name}]")
        for doc in docs[:2]:
            source = doc.metadata.get("source", "?")
            page = doc.metadata.get("page", "?")
            preview = doc.page_content[:40].replace("\n", " | ")
            parts.append(f"   source={source}")
            parts.append(f"   page={page}")
            parts.append(f"   内容开头: {preview}")
    content = "\n".join(parts) + "\n"
    path = write_report(content)
    print(f"\n报告已保存: {path}")


if __name__ == "__main__":
    main()
