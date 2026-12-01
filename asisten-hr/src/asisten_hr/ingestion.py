"""Prepare text and metadata before building the vector index."""


def split_documents(documents, tokenizer, chunk_size=96, chunk_overlap=16):
    """Use the model tokenizer to measure chunks; final input limits are checked separately."""
    from langchain_text_splitters import RecursiveCharacterTextSplitter

    if not 0 <= chunk_overlap < chunk_size:
        raise ValueError("Overlap must be smaller than chunk size.")
    splitter = RecursiveCharacterTextSplitter.from_huggingface_tokenizer(
        tokenizer, chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    return splitter.split_documents(documents)


def read_handbooks(paths, tokenizer):
    """Extract and split HR PDFs while preserving the source page of each passage."""
    from langchain_core.documents import Document
    from pypdf import PdfReader

    pages = []
    for path in paths:
        if path.suffix.lower() != ".pdf" or not path.is_file():
            raise ValueError(f"Input harus berupa PDF referensi HR yang tersedia: {path.name}")
        document_pages = []
        # Simpan nomor halaman sebelum memecah teks agar setiap kutipan tetap bisa dilacak.
        for number, page in enumerate(PdfReader(path).pages, 1):
            if text := page.extract_text().strip():
                document_pages.append(Document(page_content=text, metadata={
                    "title": path.stem, "source_url": f"{path.stem}, halaman {number}",
                }))
        if not document_pages:
            raise ValueError(f"PDF tidak memiliki teks yang dapat diekstrak: {path.name}")
        pages.extend(document_pages)
    chunks = split_documents(pages, tokenizer)
    # Nomori setelah semua PDF digabung agar ID kutipan unik di seluruh koleksi.
    for number, chunk in enumerate(chunks, 1):
        chunk.metadata["chunk_id"] = f"hr/{number}"
    return chunks
