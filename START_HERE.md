# Mulai Asisten Kebijakan HR

Asisten Kebijakan HR adalah proyek ide nomor 6 dari AI Engineer Batch 1.
Aplikasi menjawab pertanyaan ketenagakerjaan dengan kutipan dari lima PDF
regulasi dan menghitung statistik attrition dari CSV lokal.

1. Ikuti [panduan menjalankan aplikasi](asisten-hr/README.md#menjalankan-asisten-kebijakan-hr)
   untuk menyiapkan Python, Qdrant Cloud, OpenRouter, dan Gradio.
2. Jika ingin membangun sendiri, ikuti [urutan implementasi](asisten-hr/docs/hr_implementation_guide.md).
   Latihan pertama mencari kutipan THR secara lokal tanpa akun cloud.
3. Di Gradio, coba satu pertanyaan regulasi dan satu pertanyaan statistik.
   Jawaban regulasi menampilkan dokumen dan halaman yang dikutip.

## Berkas proyek

| Berkas | Isi |
|---|---|
| [Dokumen referensi HR](asisten-hr/data/raw/README.md) | Lima PDF publik untuk pencarian regulasi |
| [Dataset IBM HR Analytics di Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset) | Unduh CSV untuk perhitungan statistik lokal |
| [Arsitektur](asisten-hr/docs/architecture.md) | Alur aplikasi dari dokumen sampai jawaban |
| [Catatan QA](asisten-hr/reports/qa/STATUS.md) | Cara mengulang pengujian |

## Pilih versi aplikasi

Gunakan [versi OpenRouter](asisten-hr/README.md) atau
[versi Microsoft Foundry](asisten-hr_azure/README.md). Keduanya memakai
PDF regulasi yang sama dan menghitung statistik dari CSV lokal.
Versi Microsoft Foundry memakai Azure OpenAI dan Azure AI Search untuk alur RAG.
