"""vectorstores 模块单元测试。"""

import unittest

from rag3 import embedders, vectorstores


class TestBuildVectorstore(unittest.TestCase):
    def test_retriever_returns_relevant_doc(self):
        texts = ["关于计算机系的介绍", "关于体育系的介绍", "关于计算机系的课程"]
        embeddings, backend = embedders.get_embeddings()
        vectorstore = vectorstores.build_vectorstore(
            texts, embeddings, ids=["a", "b", "c"]
        )
        retriever = vectorstores.make_retriever(vectorstore, k=2)
        docs = vectorstores.retrieve_docs("关于体育系的介绍", retriever, k=1)
        self.assertEqual(len(docs), 1)
        self.assertIn("体育系", docs[0].page_content)


if __name__ == "__main__":
    unittest.main()
