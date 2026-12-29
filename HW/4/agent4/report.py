"""轻量报告输出：将多行文本写入 results/ 目录。"""

from pathlib import Path

from agent4 import config


def write_report(filename: str, lines: list[str]) -> Path:
    """将 lines 写入 results/<filename>，返回文件路径。"""
    OUTPUT_DIR: Path = config.RESULTS_DIR
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / filename
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path
