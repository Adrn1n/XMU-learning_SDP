"""embedders 模块单元测试。"""

import unittest

from rag3 import embedders


class TestGetEmbeddings(unittest.TestCase):
    def test_backend_is_deterministic_fallback_without_key(self):
        embeddings, backend = embedders.get_embeddings()
        self.assertIn("DeterministicFakeEmbedding", backend)


class TestEmbedTexts(unittest.TestCase):
    def test_same_text_same_vector(self):
        vectors, backend = embedders.embed_texts(["hello world", "hello world"])
        self.assertEqual(len(vectors), 2)
        self.assertEqual(vectors[0], vectors[1])

    def test_vector_dimensions(self):
        vectors, _ = embedders.embed_texts(["a", "b"])
        for vector in vectors:
            self.assertEqual(len(vector), embedders.config.EMBEDDING_SIZE)


if __name__ == "__main__":
    unittest.main()
