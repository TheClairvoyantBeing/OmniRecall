#!/usr/bin/env python3
"""
Unit Test Suite for OmniRecall Core RAG & Ingestion Engine
"""

import unittest
import tempfile
import os
import shutil
import base64
from pathlib import Path
import sys

# Ensure repository root is on PYTHONPATH
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.ingest.chunker import chunk_text, format_activity_chunk, chunk_activities
from src.memory.vector_store import VectorStore
from src.rag.retriever import Retriever
from src.ingest.image_parser import encode_image, ImageParser


class MockLLMClient:
    def __init__(self):
        self.api_key = "mock_key"
        self.invoke_url = "https://mock.nvidia.com"
        self.model = "mock-mistral"
        self.last_prompt = None

    def chat_completion(self, prompt: str, system_prompt: str = None, **kwargs) -> str:
        self.last_prompt = prompt
        return f"Synthesized answer based on prompt length {len(prompt)}"


class TestOmniRecall(unittest.TestCase):

    def setUp(self):
        self.test_dir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.test_dir, ignore_errors=True)

    def test_text_chunking(self):
        sample_text = "OmniRecall provides personal memory indexing. " * 30  # ~1380 chars
        chunks = chunk_text(sample_text, chunk_size=500, overlap=50, min_chunk_size=50)

        self.assertGreater(len(chunks), 1)
        for chunk in chunks:
            self.assertGreaterEqual(len(chunk), 50)
            self.assertLessEqual(len(chunk), 550)

        # Empty string handling
        self.assertEqual(chunk_text(""), [])
        self.assertEqual(chunk_text("   "), [])

    def test_activity_formatting(self):
        activity = {
            "product": "Google Chrome",
            "content": "Searched for Antigravity autonomous coding agents",
            "timestamp": "2026-09-05 12:00:00"
        }
        formatted = format_activity_chunk(activity)
        self.assertIn("Product: Google Chrome", formatted)
        self.assertIn("Antigravity autonomous coding agents", formatted)
        self.assertIn("2026-09-05 12:00:00", formatted)

        chunked = chunk_activities([activity, {"product": "Docs", "content": ""}])
        self.assertEqual(len(chunked), 1)

    def test_vector_store_deduplication(self):
        db_dir = os.path.join(self.test_dir, "chroma_test")
        vs = VectorStore(db_path=db_dir)

        docs = ["User worked on Machine Learning", "User read Deep Learning paper"]
        metas = [{"source": "note1.md"}, {"source": "note2.md"}]
        ids = ["doc_001", "doc_002"]

        inserted = vs.add_data(docs, metas, ids)
        self.assertEqual(inserted, 2)
        self.assertEqual(vs.count(), 2)

        # Try inserting duplicates
        re_inserted = vs.add_data(docs, metas, ids, overwrite=False)
        self.assertEqual(re_inserted, 0)
        self.assertEqual(vs.count(), 2)

    def test_retriever_context_and_citations(self):
        vs = VectorStore(db_path=os.path.join(self.test_dir, "chroma_retriever"))
        vs.add_data(
            documents=["Reviewed pull request for audio equalizer filters."],
            metadatas=[{"source": "work.md", "product": "GitHub", "timestamp": "2026-09-04"}],
            ids=["act_1"]
        )

        mock_llm = MockLLMClient()
        retriever = Retriever(vs, mock_llm)

        # Test empty result fallback
        empty_vs = VectorStore(db_path=os.path.join(self.test_dir, "chroma_empty"))
        empty_retriever = Retriever(empty_vs, mock_llm)
        res = empty_retriever.search_and_reason("nonexistent query")
        self.assertIn("No relevant records found", res)

        # Test context building with citations
        context = retriever.build_context_with_citations(
            documents=["Visited documentation site"],
            metadatas=[{"source": "browser.html", "product": "Chrome", "timestamp": "2026-09-05"}]
        )
        self.assertIn("Source: browser.html", context)
        self.assertIn("Product: Chrome", context)
        self.assertIn("Timestamp: 2026-09-05", context)

    def test_image_encoder(self):
        img_path = os.path.join(self.test_dir, "test.png")
        # Write dummy binary
        with open(img_path, "wb") as f:
            f.write(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01")

        b64 = encode_image(img_path)
        self.assertTrue(len(b64) > 0)

        parser = ImageParser(MockLLMClient())
        missing_err = parser.describe_image("non_existent_img.jpg")
        self.assertIn("Error: Image", missing_err)


if __name__ == "__main__":
    unittest.main()
