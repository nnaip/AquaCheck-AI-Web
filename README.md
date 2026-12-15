# AquaCheck AI

Mini Project Kecerdasan Buatan — klasifikasi kelayakan air menggunakan Random Forest (200 pohon keputusan). Antarmuka HTML, CSS, JavaScript; inferensi pipeline ONNX melalui ONNX Runtime Web 1.23.2 (WASM). Aplikasi statis tidak membutuhkan server inferensi Python atau Streamlit. Python digunakan untuk pelatihan, konversi, persiapan aset, dan server HTTP lokal opsional.

## Menjalankan aplikasi

1. Ekstrak isi paket pembaruan ke folder aplikasi web yang sudah ada. Pertahankan `models/aquacheck_model.onnx`, `models/conversion_validation.json`, `data/water_potability.csv`, skrip konversi dan `.venv` lokal. Ketiga aset tersebut tidak dibuat ulang atau ditimpa oleh paket pembaruan. Jika dataset hanya terdapat di `dist/data/`, skrip akan menyalinnya kembali ke `data/`.
2. Jalankan dari direktori aplikasi di PowerShell:

```powershell
.\.venv\Scripts\python.exe prepare_web.py
.\.venv\Scripts\python.exe -m http.server 8080 --bind 127.0.0.1 --directory dist
```

Jika tidak memakai virtual environment, Python 3 dapat menjalankan kedua perintah di atas tanpa dependensi tambahan. Untuk dataset di lokasi lain, tambahkan `--dataset "D:\lokasi\water_potability.csv"` pada perintah pertama. Buka http://localhost:8080. Jangan membuka index.html melalui file://.

## Pengujian penerimaan

- Prediksi contoh notebook: kelas 0, skor 56,58% / 43,42%.
- Ubah kesadahan menjadi 400 dan sulfat menjadi 500: kelas 1, skor 35,00% / 65,00%. Peringatan rentang latih harus terlihat sebelum dan sesudah prediksi.
- Reset seluruh parameter; hasil sebelumnya harus hilang. Unduh CSV dan periksa sembilan parameter, label dan dua skor.
- Jalankan Uji kesetaraan browser: kedua contoh harus Lulus (toleransi selisih skor 0,0001). Ini bukan pengujian ulang 819 sampel di browser.
- Periksa semua tujuh halaman, filter dataset, unggah CSV, pemulihan dataset asli, pemilihan metrik, confusion matrix tiap seed dan navigasi mobile.

## Publikasi dan pengumpulan

Unggah folder `dist` ke layanan hosting statis, misalnya Netlify. Tidak perlu build command di hosting. Periksa izin distribusi dataset dan aset sebelum publikasi. Runtime JavaScript/WASM dimuat dari jsDelivr dengan versi tetap; inferensi pertama memerlukan akses internet ke CDN. Periksa lagi prediksi, unduhan dan navigasi melalui URL publik pada jendela incognito. Untuk revisi, jalankan prepare_web.py lagi lalu unggah dist yang baru.

Sertakan source code, dataset yang boleh dibagikan atau petunjuk pengunduhan, model ONNX, laporan validasi konversi, hasil eksperimen, dan notebook pelatihan asli dalam berkas tugas. Jangan sertakan .venv, cache Python, kredensial, atau arsip duplikat. Simpan riwayat prototipe awal secara terpisah.

## Data dan metodologi

Dataset Water Potability: https://www.kaggle.com/datasets/adityakadiwal/water-potability. 3.276 sampel, sembilan fitur, split 75%/25% (2.457 latih, 819 uji). Imputasi median pada pipeline latih; GridSearchCV stratified 5-fold dengan 18 kandidat dan refit F1. Akurasi model final 65,20%; rata-rata uji normal 66,50% dari tiga seed. Data uji telah diperiksa sebelumnya dan bukan validasi eksternal. Model dan hasil eksperimen tidak dilatih ulang atau dimodifikasi pada pembaruan frontend.

`models/evaluation.json` dan `models/cv_results.csv` berasal dari arsip model sebelumnya; `evaluation/` berisi lima berkas eksperimen asli. `models/aquacheck_model.onnx` dan `models/conversion_validation.json` berasal dari hasil konversi lokal pengguna. Skrip `convert_aquacheck_onnx.py` dapat digunakan untuk reproduksi dengan aset PKL dan dataset asli menggunakan `--source` yang menunjuk ke folder berisi `models/` dan `data/`.

## Transparansi dan batasan

Prototipe awal menggunakan Streamlit, kemudian dimigrasikan menjadi aplikasi statis dengan inferensi ONNX di browser tanpa training ulang. ChatGPT membantu frontend, skrip konversi, dan perbaikan kode; Google Antigravity membantu pengembangan prototipe awal. Pengguna menjalankan konversi dan menguji aplikasi. AquaCheck AI bukan alat penentu keamanan air minum. Skor tidak terkalibrasi sebagai probabilitas keamanan; keputusan konsumsi membutuhkan uji laboratorium yang sesuai.
