
# AquaCheck AI

AquaCheck AI merupakan mini project mata kuliah Kecerdasan Buatan yang menggunakan algoritma Random Forest untuk mengklasifikasikan kelayakan air berdasarkan sembilan parameter kualitas air.

Proses pelatihan, optimasi, dan pengujian model dilakukan menggunakan Python melalui Google Colab. Model hasil optimasi kemudian dikonversi ke format ONNX dan diimplementasikan dalam aplikasi web agar dapat digunakan secara langsung melalui browser.

## Akses Proyek

- [Website AquaCheck AI](https://aquacheck-ai.netlify.app)
- [Google Colab - Training Random Forest](https://colab.research.google.com/github/nnaip/AquaCheck-AI-Web/blob/main/training/AquaCheck_Training.ipynb)
- [Google Colab - Optimasi Random Forest](https://colab.research.google.com/github/nnaip/AquaCheck-AI-Web/blob/main/training/AquaCheck_Optimasi_RandomForest.ipynb)
- [Google Colab - Pengujian Random Forest](https://colab.research.google.com/github/nnaip/AquaCheck-AI-Web/blob/main/training/AquaCheck_Pengujian_RandomForest.ipynb)
- [Water Potability Dataset](https://www.kaggle.com/datasets/adityakadiwal/water-potability)

## Dataset

Dataset yang digunakan adalah Water Potability Dataset dari Kaggle dengan total 3.276 sampel dan sembilan parameter kualitas air:

- pH
- Hardness
- Solids
- Chloramines
- Sulfate
- Conductivity
- Organic Carbon
- Trihalomethanes
- Turbidity

Data dibagi menjadi 75% data latih (2.457 sampel) dan 25% data uji (819 sampel) menggunakan stratified split. Missing values ditangani menggunakan imputasi median.

Target klasifikasi terdiri dari dua kelas:

- Kelas 0: Tidak layak menurut model.
- Kelas 1: Layak menurut model.

## Algoritma

Random Forest digunakan sebagai algoritma klasifikasi dengan menggabungkan hasil prediksi dari sejumlah pohon keputusan.

Optimasi hyperparameter dilakukan menggunakan GridSearchCV dengan 18 kandidat konfigurasi dan stratified 5-fold cross-validation.

Konfigurasi model final:

| Parameter | Nilai |
|---|---|
| n_estimators | 200 |
| max_depth | 12 |
| min_samples_leaf | 5 |
| max_features | 0.7 |
| class_weight | balanced |
| criterion | gini |
| random_state | 42 |

## Hasil Evaluasi

Perbandingan hasil evaluasi model awal dan model setelah optimasi:

| Metrik | Model Awal | Model Optimasi |
|---|---:|---:|
| Accuracy | 65,32% | 65,20% |
| Precision | 57,44% | 57,58% |
| Recall | 43,44% | 41,56% |
| Specificity | 79,36% | 80,36% |
| F1-score | 49,47% | 48,28% |

Model final dipilih berdasarkan F1-score cross-validation terbaik sebesar 50,25%. Pemilihan konfigurasi dilakukan menggunakan data latih melalui GridSearchCV, bukan berdasarkan akurasi pada data uji.

Hasil optimasi tidak meningkatkan seluruh metrik pada data uji. Namun, model final memiliki akurasi yang lebih tinggi dibandingkan baseline kelas mayoritas sebesar 60,93%.

## Pengujian Skenario

Pengujian dilakukan menggunakan tiga skenario dengan random seed 42, 123, dan 2026.

| Skenario | Rata-rata Akurasi | Standar Deviasi |
|---|---:|---:|
| Normal | 66,50% | 1,13% |
| Lebih sulit | 63,17% | 1,31% |
| Batas atau kegagalan | 61,21% | 0,98% |

Skenario normal menggunakan data uji tanpa gangguan tambahan. Skenario lebih sulit dilakukan dengan menambahkan missing values, sedangkan skenario batas atau kegagalan dilakukan dengan memberikan noise pada data masukan.

Hasil pengujian menunjukkan adanya penurunan performa ketika kondisi data menjadi lebih sulit. Hasil lengkap eksperimen tersedia pada folder `evaluation/`.

## Notebook Google Colab

Implementasi Random Forest dibagi menjadi tiga notebook yang tersedia pada folder `training/`.

| Notebook | Keterangan |
|---|---|
| AquaCheck_Training.ipynb | Preprocessing, pelatihan, dan evaluasi model awal. |
| AquaCheck_Optimasi_RandomForest.ipynb | Optimasi hyperparameter dan pelatihan model final. |
| AquaCheck_Pengujian_RandomForest.ipynb | Pengujian tiga skenario, baseline, dan penelusuran pohon keputusan. |

Ketiga notebook dapat dijalankan menggunakan Google Colab dengan runtime CPU. Dataset diambil secara otomatis dari GitHub sehingga tidak perlu diunggah secara manual.

Untuk menjalankan notebook, buka tautan Google Colab pada bagian Akses Proyek, hubungkan runtime, kemudian pilih Run all.

Setelah proses selesai, hasil eksperimen akan otomatis diunduh dalam bentuk ZIP:

- `AquaCheck_Training_Output.zip`
- `AquaCheck_Optimized_Output.zip`
- `AquaCheck_Hasil_Pengujian.zip`

## Implementasi Model ONNX

Model Random Forest hasil optimasi dikonversi ke format ONNX tanpa melakukan pelatihan ulang.

Validasi konversi dilakukan terhadap 821 sampel dengan hasil:

- Jumlah perbedaan label: 0
- Selisih maksimum skor: 0,000000250
- Pengujian kesetaraan browser: 2 dari 2 contoh lulus

Validasi tersebut menunjukkan kesetaraan hasil prediksi sebelum dan sesudah konversi, bukan akurasi model sebesar 100%.

Model ONNX dijalankan menggunakan ONNX Runtime Web melalui WebAssembly (WASM), sehingga proses prediksi dapat dilakukan langsung di browser tanpa server inferensi Python.

## Fitur Aplikasi

- Dashboard
- Prediksi kualitas air
- Eksplorasi dataset
- Evaluasi model
- Pengujian skenario
- Visualisasi algoritma Random Forest
- Peringatan parameter di luar rentang data latih
- Unduh hasil prediksi dalam format CSV
- Validasi kesetaraan model ONNX

## Teknologi

- Python
- Google Colab
- Scikit-learn
- Pandas dan NumPy
- HTML, CSS, dan JavaScript
- ONNX Runtime Web
- Netlify
- Git dan GitHub

## Struktur Folder

```text
AquaCheck-AI-Web/
├── assets/
├── data/
│   └── water_potability.csv
├── evaluation/
│   ├── hasil_pengulangan.csv
│   ├── konfigurasi_pengujian.json
│   ├── penelusuran_pohon.csv
│   ├── probabilitas_pohon.csv
│   └── ringkasan_skenario.csv
├── models/
│   ├── aquacheck_model.onnx
│   ├── conversion_validation.json
│   ├── cv_results.csv
│   └── evaluation.json
├── training/
│   ├── AquaCheck_Training.ipynb
│   ├── AquaCheck_Optimasi_RandomForest.ipynb
│   └── AquaCheck_Pengujian_RandomForest.ipynb
├── .gitignore
├── _headers
├── convert_aquacheck_onnx.py
├── index.html
├── prepare_web.py
└── README.md
```

## Menjalankan Aplikasi Secara Lokal

Pastikan Git dan Python sudah terpasang.

Clone repository:

```bash
git clone https://github.com/nnaip/AquaCheck-AI-Web.git
cd AquaCheck-AI-Web
```

Persiapkan aplikasi:

```bash
python prepare_web.py
```

Jalankan server lokal:

```bash
python -m http.server 8080 --bind 127.0.0.1 --directory dist
```

Buka `http://localhost:8080` melalui browser.

Model ONNX sudah tersedia dalam repository sehingga tidak perlu melakukan pelatihan ulang untuk menjalankan aplikasi. Koneksi internet diperlukan untuk memuat ONNX Runtime Web dari CDN.

Apabila ingin melakukan konversi ulang model, gunakan file PKL yang dihasilkan oleh notebook optimasi Random Forest.

## Deployment

Aplikasi AquaCheck AI dipublikasikan melalui Netlify menggunakan folder `dist` yang dihasilkan dari `prepare_web.py`.

Aplikasi dapat diakses melalui:

https://aquacheck-ai.netlify.app

## Keterbatasan

- Dataset belum mewakili seluruh kondisi kualitas air di dunia nyata.
- Terdapat missing values dan ketidakseimbangan kelas pada dataset.
- Kemampuan model dalam mengenali kelas layak masih terbatas.
- Performa model menurun ketika data masukan mengalami gangguan.
- Belum dilakukan validasi menggunakan dataset eksternal.

AquaCheck AI dikembangkan sebagai prototipe akademik. Hasil prediksi tidak dapat dijadikan acuan langsung untuk menentukan keamanan air minum dan tidak menggantikan pengujian laboratorium.

## Catatan Pengembangan

Prototipe awal menggunakan Streamlit sebelum dikembangkan menjadi aplikasi web dengan inferensi ONNX.

ChatGPT dan Google Antigravity digunakan sebagai alat bantu dalam pengembangan aplikasi, penjelasan algoritma, dan perbaikan kode. Hasil pengembangan diverifikasi melalui pengujian ulang notebook, validasi konversi model, serta pengujian aplikasi secara lokal dan online.

## Referensi

- [Water Potability Dataset](https://www.kaggle.com/datasets/adityakadiwal/water-potability)
- [Scikit-learn - Random Forest Classifier](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html)
- [Scikit-learn - GridSearchCV](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GridSearchCV.html)
- [ONNX Runtime Web](https://onnxruntime.ai/docs/tutorials/web/)
- [Google Colab](https://colab.research.google.com/)
- [Netlify](https://www.netlify.com/)

---

**AquaCheck AI**

Mini Project Kecerdasan Buatan  
Teknik Komputer  
Universitas Negeri Semarang  
2026
