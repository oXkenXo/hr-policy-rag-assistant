# Asisten Kebijakan HR

Asisten belajar berbasis RAG untuk bertanya tentang regulasi ketenagakerjaan
Indonesia. Jawaban regulasi merujuk ke kutipan dari lima PDF resmi. Statistik
attrition dihitung dari CSV di komputer pengguna.

## Mulai

1. Ikuti [panduan menjalankan aplikasi](asisten-hr/README.md#menjalankan-asisten-kebijakan-hr)
   untuk menyiapkan Python, Qdrant Cloud, OpenRouter, dan Gradio.
2. Untuk fitur statistik, unduh CSV dari
   [IBM HR Analytics di Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset).
   Letakkan `WA_Fn-UseC_-HR-Employee-Attrition.csv` di folder yang sama dengan
   README ini. Dataset merupakan contoh fiktif untuk latihan.
3. Jalankan `python -m frontend.hr_policy` dari folder `asisten-hr`.
   Pilih contoh pertanyaan di Gradio dan periksa angka atau sumber jawabannya.

## Belajar dari awal

[Code-along siswa](asisten-hr/docs/hr_student_code_along.md) menyediakan enam
tahap dengan kode siap salin dari folder kosong. Latihan pencarian lokal bisa
dimulai dengan satu PDF tanpa akun cloud.

- [Arsitektur aplikasi](asisten-hr/docs/architecture.md)
- [Sumber dan PDF regulasi](asisten-hr/data/raw/README.md)
- [Perintah dan cakupan pengujian](asisten-hr/reports/qa/STATUS.md)

Simpan API key di `asisten-hr/.env`. Gunakan
[`.env.example`](asisten-hr/.env.example) sebagai template.

## Versi Microsoft Foundry

[Asisten Kebijakan HR versi Azure](asisten-hr_azure/README.md) ada di folder
`asisten-hr_azure`. Versi ini memakai Azure OpenAI untuk embedding dan generasi
jawaban, Azure AI Search untuk pencarian hybrid, dan Microsoft Entra ID untuk
autentikasi. Statistik CSV dihitung secara lokal.
