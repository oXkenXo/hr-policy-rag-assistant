"""Pemeriksaan integrasi Qdrant lokal dan sumber PDF HR."""
import os
from pathlib import Path

import pytest
from langchain_core.documents import Document
from langchain_core.embeddings import DeterministicFakeEmbedding

from asisten_hr.embeddings import DIMENSIONS, get_embeddings, get_tokenizer
from asisten_hr.ingestion import read_handbooks
from asisten_hr.pipeline import ask
from asisten_hr.vector_store import create_vector_store, index_documents

THR_PDF = Path(__file__).resolve().parents[1] / "data/raw/Permenaker No. 6 Tahun 2016 - THR.pdf"


def test_qdrant_real_library():
    # Embedding pengganti menguji penyimpanan dan pencarian, bukan relevansi jawaban.
    embeddings = DeterministicFakeEmbedding(size=DIMENSIONS)
    documents = [Document(page_content="Kutipan uji tentang THR.", metadata={"chunk_id": "hr/1"})]

    def tokenizer(text, **kwargs):
        return {"input_ids": [1, 2]}

    store = create_vector_store(embeddings)
    try:
        assert index_documents(store, documents, tokenizer) == 1
        assert index_documents(store, documents, tokenizer) == 1
        result = ask("Kapan THR dibayar?", store, tokenizer)
        assert [doc.metadata["chunk_id"] for doc in result["evidence"]] == ["hr/1"]
    finally:
        store.client.close()


@pytest.mark.skipif(os.getenv("RUN_MODEL_TEST") != "1", reason="opt in to loading the MiniLM model")
def test_actual_minilm_and_qdrant():
    tokenizer = get_tokenizer()
    documents = read_handbooks([THR_PDF], tokenizer)
    store = create_vector_store(get_embeddings())
    try:
        assert index_documents(store, documents, tokenizer) == len(documents)
        result = ask("Kapan THR dibayar?", store, tokenizer)
        assert any(
            doc.metadata["source_url"].endswith("halaman 5")
            and "hari sebelum" in " ".join(doc.page_content.lower().split())
            for doc in result["evidence"]
        )
    finally:
        store.client.close()
