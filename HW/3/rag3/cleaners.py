"""数据清洗模块。

原始爬取文件形如：
    URL: https://...
    标题: xxx
    爬取时间: ...
    ------------------------------------------------------------
    <内容行>
    首页
    上页
    1
    2
    下页
    尾页

清洗规则：
- 丢弃 "URL:" / "标题:" / "爬取时间:" 头；
- 丢弃分隔线（全为分隔字符的行）；
- 丢弃导航 junk（首页/上页/下页/尾页/分页点/问号等）；
- 丢弃空白行，行内尾部空白去除。
"""

from dataclasses import dataclass
from pathlib import Path

from rag3 import config


@dataclass
class RawPage:
    """原始爬取页面（尚未清洗）。"""

    source: str
    title: str
    text: str


@dataclass
class CleanedDoc:
    """清洗后可进入切片的文档。"""

    source: str
    title: str
    text: str


def is_header_line(line: str) -> bool:
    """判断是否为爬取元信息头（URL/标题/爬取时间）。"""
    return line.startswith(config.HEADER_PREFIXES)


def is_separator_line(line: str) -> bool:
    """判断是否为分隔线（由分隔字符组成）。"""
    stripped = line.strip()
    if not stripped:
        return False
    return all(ch in config.SEPARATOR_CHARS for ch in stripped)


def is_nav_junk_line(line: str) -> bool:
    """判断是否为导航 junk（首页/上页/下页/尾页/分页点/纯数字）。"""
    stripped = line.strip()
    if stripped in config.NAV_JUNK_LINES:
        return True
    return bool(stripped) and all(ch.isdigit() or ch in ".…?-" for ch in stripped)


def count_dropped_lines(text: str) -> int:
    """统计文本中被清洗丢弃的行（头、分隔线、导航 junk、空白行）。"""
    count = 0
    for line in text.splitlines():
        if not line.strip():
            count += 1
            continue
        if is_header_line(line) or is_separator_line(line) or is_nav_junk_line(line):
            count += 1
    return count


def clean_text(text: str) -> str:
    """对单页文本执行清洗，返回干净文本。"""
    kept: list[str] = []
    for line in text.splitlines():
        if is_header_line(line):
            continue
        if is_separator_line(line):
            continue
        if is_nav_junk_line(line):
            continue
        if not line.strip():
            continue
        kept.append(line.rstrip())
    cleaned = "\n".join(kept).strip()
    return cleaned + "\n" if cleaned else ""


def extract_title(text: str) -> str:
    """从文本中提取 "标题: xxx" 头；无则回退到空串。"""
    for line in text.splitlines():
        if line.startswith("标题:"):
            return line[len("标题:") :].strip()
    return ""


def load_raw_pages(data_dir: str | Path | None = None) -> list[RawPage]:
    """加载 data 目录下的原始页面（跳过 SKIP_RAW_FILES 中的合并文件）。"""
    base = Path(data_dir) if data_dir is not None else config.DATA_DIR
    pages: list[RawPage] = []
    for path in sorted(base.glob(config.RAW_FILE_GLOB)):
        if path.name in config.SKIP_RAW_FILES:
            continue
        text = path.read_text(encoding="utf-8")
        pages.append(RawPage(source=path.name, title=extract_title(text), text=text))
    return pages


def clean_pages(pages: list[RawPage]) -> list[CleanedDoc]:
    """对 RawPage 列表执行清洗，返回 CleanedDoc 列表。"""
    return [
        CleanedDoc(source=p.source, title=p.title, text=clean_text(p.text))
        for p in pages
    ]


def clean_all(data_dir: str | Path | None = None) -> list[CleanedDoc]:
    """加载并清洗全部原始页面，返回 CleanedDoc 列表。"""
    return clean_pages(load_raw_pages(data_dir))
