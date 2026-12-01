# Asisten Kebijakan HR

Asisten belajar berbasis RAG untuk bertanya tentang regulasi ketenagakerjaan
Indonesia. Jawaban regulasi merujuk ke kutipan dari lima PDF resmi. Statistik
attrition dihitung dari CSV di komputer pengguna.

## Mulai

1. Ikuti [panduan menjalankan aplikasi](finguide-ai/README.md#menjalankan-asisten-kebijakan-hr)
   untuk menyiapkan Python, Qdrant Cloud, OpenRouter, dan Gradio.
2. Untuk fitur statistik, unduh CSV dari
   [IBM HR Analytics di Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset).
   Letakkan `WA_Fn-UseC_-HR-Employee-Attrition.csv` di folder yang sama dengan
   README ini. Dataset merupakan contoh fiktif untuk latihan.
3. Jalankan `python -m frontend.hr_policy` dari folder `finguide-ai`.
   Pilih contoh pertanyaan di Gradio dan periksa angka atau sumber jawabannya.

## Belajar dari awal

[Code-along siswa](finguide-ai/docs/hr_student_code_along.md) menyediakan enam
tahap dengan kode siap salin dari folder kosong. Latihan pencarian lokal bisa
dimulai dengan satu PDF tanpa akun cloud.

- [Arsitektur aplikasi](finguide-ai/docs/architecture.md)
- [Sumber dan PDF regulasi](finguide-ai/data/raw/README.md)
- [Perintah dan cakupan pengujian](finguide-ai/reports/qa/STATUS.md)

Simpan API key di `finguide-ai/.env`. Gunakan
[`.env.example`](finguide-ai/.env.example) sebagai template.
