"""chunkers 模块单元测试。"""

import unittest

from langchain_core.documents import Document
from rag3 import chunkers, config


class TestSplitText(unittest.TestCase):
    def test_split_text_returns_nonempty_chunks(self):
        text = "第1行\n第2行\n第3行\n"
        chunks = chunkers.split_text(text)
        self.assertTrue(len(chunks) >= 1)
        for chunk in chunks:
            self.assertTrue(chunk.strip())

    def test_chunk_size_respected(self):
        text = "\n".join(f"第 {i} 行内容" for i in range(50))
        chunks = chunkers.split_text(text)
        self.assertTrue(
            all(
                len(chunk) <= config.CHUNK_SIZE + config.CHUNK_OVERLAP
                for chunk in chunks
            )
        )


class TestSplitDocuments(unittest.TestCase):
    def test_metadata_source_and_chunk(self):
        docs = [Document(page_content="a\nb\nc", metadata={"source": "f.txt"})]
        chunks = chunkers.split_documents(docs)
        for idx, chunk in enumerate(chunks):
            self.assertEqual(chunk.metadata["source"], "f.txt")
            self.assertEqual(chunk.metadata["chunk"], idx)


if __name__ == "__main__":
    unittest.main()
