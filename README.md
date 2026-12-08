# Asisten Kebijakan HR — Mini Project RAG Assistant

**Disusun oleh:** Keanu Fibie Dimasyqi  
**Laporan Lengkap (PDF):** [Laporan_Mini_Project_RAG_Keanu_Fibie_Dimasyqi.pdf](Laporan_Mini_Project_RAG_Keanu_Fibie_Dimasyqi.pdf)

Asisten tanya jawab berbasis **Retrieval-Augmented Generation (RAG)** untuk regulasi ketenagakerjaan Indonesia. Seluruh jawaban regulasi diambil dan di-*grounding* dari lima dokumen PDF resmi, disertai sitasi nama dokumen dan nomor halaman, serta menolak menjawab apabila bukti pada dokumen tidak mencukupi.

---

## Alur Sistem (RAG Pipeline)

```text
5 PDF Regulasi ─▶ Load & Split (580 Chunks) ─▶ Embeddings (CPU) ─▶ Index (Qdrant Cloud)
                                                                            │
Grounded Answer + Sitasi (OpenRouter) ◀─ Grounding Prompt ◀─ Retrieve (Top-k)
```

| Komponen | Implementasi di `asisten-hr` |
|---|---|
| **Document Loader & Splitter** | `pypdf.PdfReader` + `RecursiveCharacterTextSplitter.from_huggingface_tokenizer` (`chunk_size=96`, `chunk_overlap=16` → **580 chunks**) |
| **Embeddings** | `paraphrase-multilingual-MiniLM-L12-v2` (dijalankan lokal di CPU) |
| **Vector Store** | Qdrant Cloud (*Cosine Similarity*) |
| **LLM & Grounding** | OpenRouter (`openrouter/free` dengan *strict JSON Schema* `Answer` & `citation_ids`) |
| **Antarmuka** | Gradio (`http://127.0.0.1:7860`) |

---

## Dataset (5 PDF Regulasi Ketenagakerjaan)

Seluruh dokumen sumber tersimpan di [`asisten-hr/data/raw/`](asisten-hr/data/raw/README.md):

| No | Dokumen | Cakupan |
|---|---|---|
| 1 | `PP No. 35 Tahun 2021 - Referensi Regulasi.pdf` | PKWT, alih daya, waktu kerja, waktu istirahat, dan PHK |
| 2 | `PP No. 45 Tahun 2015 - Jaminan Pensiun.pdf` | Kepesertaan, iuran, dan manfaat Jaminan Pensiun |
| 3 | `Permenaker No. 6 Tahun 2016 - THR.pdf` | Penerima, besaran, dan batas waktu pembayaran THR Keagamaan |
| 4 | `UU No. 4 Tahun 2024 - Kesejahteraan Ibu dan Anak.pdf` | Cuti melahirkan, cuti pendampingan istri, dan hak ibu bekerja |
| 5 | `Permenaker No. 28 Tahun 2014 - Peraturan Perusahaan dan PKB.pdf` | Pengesahan Peraturan Perusahaan (PP) dan pendaftaran PKB |

*(Opsional: fitur statistik attrition lokal juga mendukung dataset `WA_Fn-UseC_-HR-Employee-Attrition.csv` dari [IBM HR Analytics di Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset).)*

---

## Cara Menjalankan

1. Masuk ke folder `asisten-hr` dan aktifkan virtual environment Python 3.11 / 3.12:
   ```powershell
   cd asisten-hr
   .\.venv\Scripts\Activate.ps1
   ```
   *(Jika belum membuat `.venv`, gunakan `uv venv --python 3.12 .venv` lalu `uv pip install -e ".[hr]"`.)*
2. Salin `.env.example` menjadi `.env`, lalu isi kredensial:
   ```env
   RUN_LIVE=true
   LLM_MODEL=openrouter/free
   OPENROUTER_API_KEY=<api_key_openrouter>
   QDRANT_HOST=<url_cluster_qdrant_cloud>
   QDRANT_API_KEY=<api_key_qdrant_cloud>
   ```
3. Jalankan aplikasi Gradio:
   ```powershell
   python -m frontend.hr_policy
   ```
   Buka `http://127.0.0.1:7860` di browser.

---

## Dokumentasi Pengujian (4 Skenario Mini Project)

### Test 1 — Direct Question
> *"Kapan THR keagamaan wajib dibayarkan sesuai Permenaker Nomor 6 Tahun 2016?"*
- **Hasil:** Menjawab paling lambat **7 hari sebelum Hari Raya Keagamaan** (`Permenaker No. 6 Tahun 2016 - THR, halaman 5`, chunk `hr/430`).

![Test 1 Direct Question](docs/screenshots/test_1_direct.png)

### Test 2 — Paraphrased / Semantic Question
> *"Kalau karyawan wanita baru melahirkan, berapa lama hak cuti atau libur yang didapat?"*
- **Hasil & Evaluasi Retrieval:** Mengambil kutipan dari `UU No. 4 Tahun 2024 - Kesejahteraan Ibu dan Anak, halaman 6` (`hr/462`, tentang cuti pendampingan istri 2+3 hari). Ini menunjukkan pentingnya prinsip *Evaluate retrieval before evaluating the answer*: LLM patuh pada konteks yang terambil, namun akurasi jawaban bergantung pada kualitas *retrieval*.

![Test 2 Paraphrased Question](docs/screenshots/test_2_paraphrased.png)

### Test 3 — Question from Another Part of the Dataset
> *"Bagaimana ketentuan jangka waktu PKWT menurut PP Nomor 35 Tahun 2021?"*
- **Hasil:** Menjawab total jangka waktu PKWT termasuk perpanjangan maksimal **5 tahun** (`PP No. 35 Tahun 2021 - Referensi Regulasi, halaman 7 & 8`, chunk `hr/25`).

![Test 3 Another Dataset Part](docs/screenshots/test_3_other_doc.png)

### Test 4 — Unsupported Question (Abstention)
> *"Berapa harga saham PT Telkom hari ini?"*
- **Hasil:** Asisten menolak mengarang dan menjawab: *"Dokumen referensi HR yang tersedia belum mendukung jawaban untuk pertanyaan ini."* (`insufficient_evidence`).

![Test 4 Unsupported Question](docs/screenshots/test_4_unsupported.png)

---

## Referensi Tambahan & Versi Lain

- [Arsitektur aplikasi](asisten-hr/docs/architecture.md)
- [Code-along siswa](asisten-hr/docs/hr_student_code_along.md)
- [Perintah dan cakupan pengujian](asisten-hr/reports/qa/STATUS.md)
- [Asisten Kebijakan HR versi Azure (Microsoft Foundry)](asisten-hr_azure/README.md)
