#!/usr/bin/env python3
"""
厦门大学招生网爬虫程序
爬取本科生招生页面及其子页面的内容
用于RAG知识库构建
"""

import requests
import re
import os
import json
import time
from datetime import datetime
from urllib.parse import urljoin, urlparse
from html.parser import HTMLParser

# ============ 配置 ============
BASE_URL = "https://zs.xmu.edu.cn"
START_URL = BASE_URL + "/bks.htm"
OUTPUT_DIR = "/workspace/1/xmu_admissions_data"
DELAY = 1  # 请求间隔(秒)，礼貌爬取

# 需要爬取的子页面路径（相对BASE_URL）
SUB_PAGES = [
    "/bks.htm",                    # 本科生招生首页
    "/bks/zsdt.htm",               # 招生动态
    "/bks/zszc.htm",               # 招生政策
    "/bks/zsjh.htm",               # 招生计划
    "/bks/wnlq.htm",               # 往年录取
    "/bks/tslzs.htm",              # 特殊类招生
    "/bks/tslzs/wylbss.htm",       # 外语类保送生
    "/bks/tslzs/gspydd.htm",       # 高水平运动队
    "/bks/tslzs/bslqydy.htm",      # 保送录取运动员
    "/bks/tslzs/qjjh.htm",         # 强基计划
    "/bks/tslzs/ysl.htm",          # 艺术类
    "/bks/tslzs/gxzxjh_fhjh_.htm", # 高校专项计划（凤凰计划）
    "/bks/tslzs/ydxldz.htm",       # 运动训练单招
    "/bks/bkzsyxlxfs.htm",         # 本科招生院系联系方式
    "/bks/bkzyjs.htm",             # 本科专业介绍
    "/zsxc.htm",                   # 魅力厦大
    "/zsxc/mlsd/smxq.htm",         # 思明校区
    "/zsxc/mlsd/xaxq.htm",         # 翔安校区
    "/zsxc/mlsd/zzxq.htm",         # 漳州校区
    "/zsxc/mlsd/mlxyfx.htm",       # 马来西亚分校
    "/zsxc/xszbap.htm",            # 线上直播安排
    "/zsxc/xxxjxc.htm",            # 线下宣讲行程
    "/zsxc/lxfs.htm",              # 联系方式
]

# ============ HTML文本提取器 ============
class TextExtractor(HTMLParser):
    """从HTML中提取纯文本内容"""
    def __init__(self):
        super().__init__()
        self.text_parts = []
        self.skip_tags = {'script', 'style', 'noscript', 'header', 'footer', 'nav'}
        self.current_tag = None
        self.in_skip = False
        
    def handle_starttag(self, tag, attrs):
        self.current_tag = tag
        if tag in self.skip_tags:
            self.in_skip = True
        # 在块级元素后添加换行
        if tag in ('p', 'div', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'tr', 'br'):
            self.text_parts.append('\n')
    
    def handle_endtag(self, tag):
        if tag in self.skip_tags:
            self.in_skip = False
        self.current_tag = None
    
    def handle_data(self, data):
        if not self.in_skip:
            text = data.strip()
            if text:
                self.text_parts.append(text)
    
    def get_text(self):
        # 合并文本，清理多余空白
        raw = ' '.join(self.text_parts)
        # 清理多余空行和空格
        lines = [line.strip() for line in raw.split('\n')]
        lines = [line for line in lines if line]
        return '\n'.join(lines)


def extract_text_from_html(html_content):
    """从HTML中提取纯文本"""
    extractor = TextExtractor()
    extractor.feed(html_content)
    return extractor.get_text()


def clean_navigation_footer(text):
    """清理导航栏、页脚等非内容文本"""
    lines = text.split('\n')
    cleaned = []
    skip_patterns = [
        'Toggle navigation', '学校概况', '院系设置', '奖助贷', '国际交流',
        '招生类别', '硕士研究生', '博士研究生', '台港澳侨生', '国际学生',
        '招生宣传', '魅力厦大', '思明校区', '翔安校区', '漳州校区',
        '马来西亚分校', '线上直播安排', '线下宣讲行程', '联系方式',
        '党建工作', '理论学习', '支部动态', '政策法规', '下载区',
        '本科生招生', '硕博士招生', '台港澳侨招生', '部门介绍', 'ENGLISH',
        '所在位置：', '首页 上页', '下页 尾页', '首页', '管理入口',
        '相关链接', '阳光高考平台', '中国研究生招生信息网',
        '内地 (祖国大陆) 高校面向港澳台招生信息网',
        '境内招考', '台港澳侨招考', '国际生招考', '传真',
        '通信地址', '邮政编码', '信箱', '© 2021', 'ICP',
        '版权所有', '厦门大学招生与考试办公室',
    ]
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        # 跳过导航/页脚行
        is_nav = any(stripped == p or stripped.startswith(p) for p in skip_patterns)
        if is_nav:
            continue
        # 跳过过短的重复行（可能是菜单项）
        if len(stripped) <= 2:
            continue
        # 跳过纯数字/箭头/分隔符
        if re.match(r'^[\d\s\-—→→·•]+$', stripped):
            continue
        cleaned.append(stripped)
    
    # 去重连续相同行 AND 整体去重（如果同一行出现3次以上则认为是导航重复）
    from collections import Counter
    line_counts = Counter(cleaned)
    deduped = []
    prev = None
    for line in cleaned:
        # 跳过连续重复或出现次数过多的行
        if line == prev or line_counts[line] > 3:
            continue
        deduped.append(line)
        prev = line
    
    return '\n'.join(deduped)


def extract_links(html_content, base_url):
    """从HTML中提取所有链接"""
    links = []
    pattern = r'<a[^>]+href=["\']([^"\']+)["\'][^>]*>(.*?)</a>'
    matches = re.findall(pattern, html_content, re.DOTALL | re.IGNORECASE)
    for href, text in matches:
        full_url = urljoin(base_url, href)
        clean_text = re.sub(r'<[^>]+>', '', text).strip()
        if full_url.startswith(BASE_URL) and full_url not in links:
            links.append(full_url)
    return links


def fetch_page(url, timeout=30):
    """获取页面内容"""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.9',
        'Referer': BASE_URL + '/',
    }
    try:
        response = requests.get(url, headers=headers, timeout=timeout, verify=True)
        response.encoding = response.apparent_encoding or 'utf-8'
        if response.status_code == 200:
            return response.text
        else:
            print(f"  [警告] HTTP {response.status_code}: {url}")
            return None
    except Exception as e:
        print(f"  [错误] 获取失败 {url}: {e}")
        return None


def save_content(url, title, text, metadata=None):
    """保存页面内容到文件"""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    # 用URL路径生成文件名
    path = urlparse(url).path.strip('/')
    if not path or path == 'bks.htm':
        filename = "bks_主页"
    else:
        filename = path.replace('/', '_').replace('.htm', '')
    
    # 保存纯文本
    txt_path = os.path.join(OUTPUT_DIR, f"{filename}.txt")
    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write(f"URL: {url}\n")
        f.write(f"标题: {title}\n")
        f.write(f"爬取时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("-" * 60 + "\n\n")
        f.write(text)
    
    # 保存JSON元数据
    if metadata:
        json_path = os.path.join(OUTPUT_DIR, f"{filename}.json")
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, ensure_ascii=False, indent=2)
    
    return txt_path


def crawl_page(url, depth=0, max_depth=2):
    """爬取单个页面"""
    print(f"{'  ' * depth}[爬取] {url}")
    
    html = fetch_page(url)
    if not html:
        return []
    
    # 提取标题
    title_match = re.search(r'<title>([^<]+)</title>', html, re.IGNORECASE)
    title = title_match.group(1).strip() if title_match else "无标题"
    
    # 提取正文内容（尝试提取主要内容区域）
    # 先尝试找到content相关区域
    content_match = re.search(
        r'<div[^>]+class="[^"]*content[^"]*"[^>]*>(.*?)</div>\s*</div>\s*</div>',
        html, re.DOTALL | re.IGNORECASE
    )
    if content_match:
        body_html = content_match.group(1)
    else:
        # 尝试其他常见内容区域
        content_match = re.search(
            r'<div[^>]+id="[^"]*content[^"]*"[^>]*>(.*?)</div>',
            html, re.DOTALL | re.IGNORECASE
        )
        if content_match:
            body_html = content_match.group(1)
        else:
            # 回退：提取body标签内内容
            body_match = re.search(r'<body[^>]*>(.*?)</body>', html, re.DOTALL | re.IGNORECASE)
            body_html = body_match.group(1) if body_match else html
    
    text = extract_text_from_html(body_html)
    
    text = clean_navigation_footer(text)
    
    # 构建元数据
    metadata = {
        "url": url,
        "title": title,
        "crawl_time": datetime.now().isoformat(),
        "depth": depth,
        "content_length": len(text),
    }
    
    # 保存
    saved_path = save_content(url, title, text, metadata)
    print(f"  [完成] 标题: {title} | 文本长度: {len(text)} 字符 | 保存至: {saved_path}")
    
    # 如果还没到最大深度，提取并爬取子链接
    discovered_urls = []
    if depth < max_depth:
        all_links = extract_links(html, url)
        for link in all_links:
            if link not in visited_urls:
                discovered_urls.append(link)
    
    return discovered_urls


def extract_main_content(html_content):
    """使用BeautifulSoup提取主要正文内容"""
    try:
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(html_content, 'lxml')
        
        # 移除脚本、样式等非内容元素
        for tag in soup(['script', 'style', 'noscript', 'form', 'iframe']):
            tag.decompose()
        
        # 尝试定位主要内容区域
        content_area = None
        
        # 优先选择 .listcolumn-con (列表页主要内容)
        content_area = soup.select_one('.listcolumn-con')
        if content_area:
            return content_area.get_text(separator='\n', strip=True)
        
        # 尝试 .main .container
        content_area = soup.select_one('.main .container.listcolumn')
        if content_area:
            return content_area.get_text(separator='\n', strip=True)
        
        # 尝试 .main div
        content_area = soup.select_one('.main')
        if content_area:
            return content_area.get_text(separator='\n', strip=True)
        
        # 回退：获取body文本
        body = soup.find('body')
        if body:
            return body.get_text(separator='\n', strip=True)
        
        return soup.get_text(separator='\n', strip=True)
    except ImportError:
        # 回退到正则提取
        body_match = re.search(r'<body[^>]*>(.*?)</body>', html_content, re.DOTALL | re.IGNORECASE)
        body_html = body_match.group(1) if body_match else html_content
        return extract_text_from_html(body_html)


def main():
    """主函数"""
    global visited_urls
    visited_urls = set()
    
    print("=" * 60)
    print("厦门大学招生网爬虫")
    print(f"起始URL: {START_URL}")
    print(f"输出目录: {OUTPUT_DIR}")
    print("=" * 60)
    
    all_content = []
    
    # 第一阶段：爬取预设页面列表
    print("\n【第一阶段】爬取预设页面列表...")
    for i, url in enumerate(SUB_PAGES):
        full_url = urljoin(BASE_URL, url)
        if full_url in visited_urls:
            continue
        visited_urls.add(full_url)
        
        html = fetch_page(full_url)
        if not html:
            continue
        
        title_match = re.search(r'<title>([^<]+)</title>', html, re.IGNORECASE)
        title = title_match.group(1).strip() if title_match else "无标题"
        
        # 提取内容
        content_match = re.search(
            r'<div[^>]+class="[^"]*content[^"]*"[^>]*>(.*?)</div>\s*</div>\s*</div>',
            html, re.DOTALL | re.IGNORECASE
        )
        if content_match:
            body_html = content_match.group(1)
        else:
            body_match = re.search(r'<body[^>]*>(.*?)</body>', html, re.DOTALL | re.IGNORECASE)
            body_html = body_match.group(1) if body_match else html
        
        text = extract_main_content(html)
        
        metadata = {
            "url": full_url,
            "title": title,
            "crawl_time": datetime.now().isoformat(),
            "source": "预设列表",
        }
        
        saved_path = save_content(full_url, title, text, metadata)
        all_content.append(metadata)
        print(f"  [{i+1}/{len(SUB_PAGES)}] {title} ({len(text)}字) -> {saved_path}")
        
        time.sleep(DELAY)
    
    # 第二阶段：从已爬取页面中发现并爬取新链接
    print("\n【第二阶段】从已爬取页面中发现新链接...")
    new_links = set()
    for url in list(visited_urls):
        html = fetch_page(url)
        if html:
            links = extract_links(html, url)
            for link in links:
                if link not in visited_urls:
                    new_links.add(link)
        time.sleep(DELAY)
    
    print(f"发现 {len(new_links)} 个新链接")
    
    # 筛选与招生相关的链接
    relevant_links = []
    for link in new_links:
        path = urlparse(link).path.lower()
        if any(kw in path for kw in ['zs', 'bks', 'xmu', 'admissions', 'zsxc', 'info']):
            relevant_links.append(link)
    
    print(f"筛选后 {len(relevant_links)} 个招生相关链接")
    
    # 爬取新发现的链接
    for i, url in enumerate(relevant_links[:20]):  # 限制20个
        if url in visited_urls:
            continue
        visited_urls.add(url)
        
        html = fetch_page(url)
        if not html:
            continue
        
        title_match = re.search(r'<title>([^<]+)</title>', html, re.IGNORECASE)
        title = title_match.group(1).strip() if title_match else "无标题"
        
        body_match = re.search(r'<body[^>]*>(.*?)</body>', html, re.DOTALL | re.IGNORECASE)
        body_html = body_match.group(1) if body_match else html
        text = extract_main_content(html)
        
        metadata = {
            "url": url,
            "title": title,
            "crawl_time": datetime.now().isoformat(),
            "source": "链接发现",
        }
        
        saved_path = save_content(url, title, text, metadata)
        all_content.append(metadata)
        print(f"  [+]{i+1} {title} ({len(text)}字)")
        
        time.sleep(DELAY)
    
    # 生成汇总索引
    print("\n【生成汇总索引】")
    index_path = os.path.join(OUTPUT_DIR, "index.json")
    with open(index_path, 'w', encoding='utf-8') as f:
        json.dump({
            "crawl_info": {
                "target": "厦门大学招生网-本科生招生",
                "base_url": BASE_URL,
                "crawl_time": datetime.now().isoformat(),
                "total_pages": len(all_content),
            },
            "pages": all_content
        }, f, ensure_ascii=False, indent=2)
    print(f"汇总索引保存至: {index_path}")
    
    # 生成RAG-ready的合并文档
    print("\n【生成RAG合并文档】")
    rag_path = os.path.join(OUTPUT_DIR, "rag_knowledge_base.txt")
    with open(rag_path, 'w', encoding='utf-8') as f:
        f.write("# 厦门大学本科生招生知识库\n")
        f.write(f"# 爬取时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"# 来源: {BASE_URL}\n")
        f.write(f"# 页面数: {len(all_content)}\n")
        f.write("=" * 60 + "\n\n")
        
        for page in all_content:
            f.write(f"\n## {page['title']}\n")
            f.write(f"**URL**: {page['url']}\n\n")
            
            # 读取对应的文本文件
            url_path = urlparse(page['url']).path.strip('/')
            if not url_path or url_path == 'bks.htm':
                fn = "bks_主页"
            else:
                fn = url_path.replace('/', '_').replace('.htm', '')
            txt_file = os.path.join(OUTPUT_DIR, f"{fn}.txt")
            if os.path.exists(txt_file):
                with open(txt_file, 'r', encoding='utf-8') as tf:
                    content = tf.read()
                    # 去掉头部信息，只保留正文
                    parts = content.split('-' * 60, 1)
                    if len(parts) > 1:
                        f.write(parts[1].strip())
            f.write("\n" + "-" * 40 + "\n")
    
    print(f"RAG知识库保存至: {rag_path}")
    
    print("\n" + "=" * 60)
    print(f"爬取完成！共爬取 {len(all_content)} 个页面")
    print(f"所有文件保存在: {OUTPUT_DIR}")
    print("=" * 60)


if __name__ == "__main__":
    main()
