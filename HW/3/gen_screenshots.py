#!/usr/bin/env python3
"""第二次作业：截图生成脚本。

读取 results/ 下的文本报告，用 PIL 渲染成 PNG，
保存到 screenshots/ 目录。截图为“终端风格”页面：深色背景 + 等宽字体 + 纯文本。

用法：
    python3 gen_screenshots.py
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent
RESULTS_DIR = BASE / "results"
SCREENSHOTS_DIR = BASE / "screenshots"

# 报告文件 -> 截图文件名
REPORT_TO_SHOT = [
    ("01_cleaning.txt", "01_cleaning.png"),
    ("02_chunking.txt", "02_chunking.png"),
    ("03_embedding.txt", "03_embedding.png"),
    ("04_vectorstore.txt", "04_vectorstore.png"),
    ("05_base_rag.txt", "05_base_rag.png"),
    ("06_optimized_rag.txt", "06_optimized_rag.png"),
]

# 中文字体：Noto Sans Mono CJK SC（等宽 + 中文），取自 Debian 的 fonts-noto-cjk 包
FONT_PATH = BASE / "assets" / "fonts" / "NotoSansCJK-Regular.ttc"
FONT_INDEX = 7  # TTC 内第 7 个字体面 = Noto Sans Mono CJK SC
FONT_FALLBACKS = [
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/opt/conda/fonts/DejaVuSans.ttf",
]
FONT_SIZE = 14
LINE_HEIGHT = 22
PADDING = 24
BACKGROUND = (30, 30, 30)
MIN_HEIGHT = 240  # 最小高度，避免图片太扁

FONT = None


def get_font():
    """加载支持中文的字体；优先项目内 Noto Sans Mono CJK SC"""
    global FONT
    if FONT is not None:
        return FONT
    candidates = [str(FONT_PATH)] + FONT_FALLBACKS
    for path in candidates:
        if not Path(path).exists():
            continue
        try:
            if path.endswith(".ttc"):
                FONT = ImageFont.truetype(path, FONT_SIZE, index=FONT_INDEX)
            else:
                FONT = ImageFont.truetype(path, FONT_SIZE)
            print(f"使用字体: {path}")
            return FONT
        except Exception as exc:  # noqa: BLE001
            print(f"字体加载失败 {path}: {exc}")
            continue
    FONT = ImageFont.load_default()
    return FONT


def wrap_line(line, max_width, draw):
    """按 max_width 像素宽度切分长行（按字符切分，兼容中文）"""
    if not line:
        return [""]
    font = get_font()
    wrapped = []
    current = ""
    for ch in line:
        candidate = current + ch
        if draw.textlength(candidate, font=font) <= max_width:
            current = candidate
        else:
            if current:
                wrapped.append(current)
            current = ch
    if current:
        wrapped.append(current)
    return wrapped


def render_text_to_image(content, width=1200):
    """将文本渲染为 PIL 图片（深色背景，等宽字体，按内容自适应高度）"""
    font = get_font()
    lines = content.split("\n")
    # 先计算总行数（考虑自动换行）
    total_lines = 0
    max_text_width = width - PADDING * 2
    for line in lines:
        wrapped = wrap_line(
            line, max_text_width, ImageDraw.Draw(Image.new("RGB", (1, 1)))
        )
        total_lines += max(len(wrapped), 1)
    img_height = max(MIN_HEIGHT, PADDING * 2 + total_lines * LINE_HEIGHT + 20)
    img = Image.new("RGB", (width, img_height), BACKGROUND)
    draw = ImageDraw.Draw(img)
    y = PADDING
    for line in lines:
        for wrapped in wrap_line(line, max_text_width, draw):
            draw.text((PADDING, y), wrapped, fill=(212, 212, 212), font=font)
            y += LINE_HEIGHT
    return img


def screenshot_file(report_name, shot_name, content):
    """渲染单个报告为 PNG"""
    img = render_text_to_image(content)
    SCREENSHOTS_DIR.mkdir(exist_ok=True)
    path = SCREENSHOTS_DIR / shot_name
    img.save(path)
    print(f"已截图: {shot_name} ({img.size[0]}x{img.size[1]})")


def main():
    for report_name, shot_name in REPORT_TO_SHOT:
        path = RESULTS_DIR / report_name
        if not path.exists():
            print(f"跳过（不存在）: {report_name}")
            continue
        content = path.read_text(encoding="utf-8")
        screenshot_file(report_name, shot_name, content)


if __name__ == "__main__":
    main()
