# Pengujian Asisten Kebijakan HR

Dari folder `asisten-hr`, aktifkan lingkungan Python lalu jalankan
`python -m pip install -e ".[hr,dev]"` dan `python -m pytest -q`.
Tes khusus HR berada di [`test_hr_policy.py`](../../tests/test_hr_policy.py).
Tes tersebut memeriksa pemilihan jalur regulasi dan statistik, pesan
konfigurasi, serta tampilan sumber dengan data contoh.

Untuk uji live, ikuti [panduan menjalankan aplikasi](../../README.md#menjalankan-asisten-kebijakan-hr).
Cocokkan nama koleksi aktif di terminal dengan dashboard Qdrant. Di Gradio,
coba satu pertanyaan regulasi bersitasi dan satu pertanyaan statistik.
Lihat [panduan implementasi](../../docs/hr_implementation_guide.md) untuk
mengulang uji pencarian lokal dan uji OpenRouter secara terpisah.

Tes MiniLM dan Qdrant lokal memakai satu PDF THR. Untuk menjalankannya,
setel variabel terminal `RUN_MODEL_TEST=1`, lalu jalankan
`python -m pytest -q tests/test_integration.py`.
