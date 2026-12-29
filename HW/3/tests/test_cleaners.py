"""cleaners 模块单元测试。"""

import unittest

from rag3 import cleaners


class TestCleanText(unittest.TestCase):
    def test_removes_header_separator_and_nav(self):
        text = "URL: https://xmu.edu.cn\n标题: 本科生-招生网\n爬取时间: 2026-01-01\n-----\n\n学校介绍内容\n首页\n上页\n1\n下页\n尾页\n"
        cleaned = cleaners.clean_text(text)
        self.assertNotIn("URL:", cleaned)
        self.assertNotIn("标题:", cleaned)
        self.assertNotIn("爬取时间:", cleaned)
        self.assertNotIn("-----", cleaned)
        self.assertNotIn("首页", cleaned)
        self.assertIn("学校介绍内容", cleaned)

    def test_keeps_content_lines(self):
        cleaned = cleaners.clean_text("第一行\n第二行\n")
        self.assertEqual(cleaned, "第一行\n第二行\n")

    def test_count_dropped_lines(self):
        text = "URL: x\n-----\n内容\n首页\n1\n尾页\n"
        self.assertEqual(cleaners.count_dropped_lines(text), 5)


class TestExtractTitle(unittest.TestCase):
    def test_extract_title(self):
        text = "URL: x\n标题: 招生动态\n爬取时间: t\n内容"
        self.assertEqual(cleaners.extract_title(text), "招生动态")

    def test_extract_title_missing(self):
        self.assertEqual(cleaners.extract_title("无标题内容"), "")


if __name__ == "__main__":
    unittest.main()
