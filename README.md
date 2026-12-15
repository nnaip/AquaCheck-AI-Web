
# AquaCheck AI

AquaCheck AI merupakan mini project mata kuliah Kecerdasan Buatan yang menggunakan algoritma Random Forest untuk mengklasifikasikan kelayakan air berdasarkan sembilan parameter kualitas air.

Proses pelatihan dan pengujian model dilakukan menggunakan Python melalui Google Colab. Model yang telah dilatih kemudian dikonversi ke format ONNX dan diimplementasikan dalam aplikasi web agar dapat digunakan secara langsung melalui browser.

## Akses Proyek

- [Website AquaCheck AI](https://aquacheck-ai.netlify.app)
- [Google Colab - Pelatihan Model](https://colab.research.google.com/github/nnaip/AquaCheck-AI-Web/blob/main/training/AquaCheck_Training.ipynb)
- [Google Colab - Optimasi Random Forest](https://colab.research.google.com/github/nnaip/AquaCheck-AI-Web/blob/main/training/AquaCheck_Optimasi_RandomForest.ipynb)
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

Data dibagi menjadi 75% data latih (2.457 sampel) dan 25% data uji (819 sampel). Missing values ditangani menggunakan imputasi median.

## Algoritma

Random Forest digunakan sebagai algoritma klasifikasi dengan konfigurasi hasil optimasi GridSearchCV sebagai berikut:

| Parameter | Nilai |
|---|---|
| n_estimators | 200 |
| max_depth | 12 |
| min_samples_leaf | 5 |
| max_features | 0.7 |
| class_weight | balanced |
| criterion | gini |

## Hasil Evaluasi

| Metrik | Hasil |
|---|---:|
| Accuracy | 65,20% |
| Precision | 57,58% |
| Recall | 41,56% |
| Specificity | 80,36% |
| F1-score | 48,28% |
| Baseline Accuracy | 60,93% |

Pengujian juga dilakukan menggunakan tiga skenario dengan random seed 42, 123, dan 2026.

| Skenario | Rata-rata Akurasi |
|---|---:|
| Normal | 66,50% |
| Lebih sulit | 63,17% |
| Batas atau kegagalan | 61,21% |

Hasil pengujian menunjukkan adanya penurunan performa ketika kondisi data menjadi lebih sulit. Data hasil eksperimen dapat dilihat pada folder `evaluation`.

## Fitur Aplikasi

- Dashboard
- Prediksi kualitas air
- Eksplorasi dataset
- Evaluasi model
- Pengujian skenario
- Visualisasi algoritma Random Forest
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

## Struktur Folder

```text
AquaCheck-AI-Web/
├── assets/
├── data/
├── evaluation/
├── models/
├── training/
├── .gitignore
├── _headers
├── convert_aquacheck_onnx.py
├── index.html
├── prepare_web.py
└── README.md
```

## Menjalankan Aplikasi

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

Model ONNX sudah tersedia sehingga tidak perlu melakukan pelatihan ulang untuk menjalankan aplikasi. Koneksi internet diperlukan untuk memuat ONNX Runtime Web dari CDN.

## Notebook dan Model

Notebook pelatihan dan optimasi Random Forest tersedia pada folder `training` dan dapat dibuka melalui Google Colab.

Lokasi dataset dan dependensi perlu disesuaikan dengan lingkungan notebook. Untuk konversi ulang ke ONNX, diperlukan model PKL hasil pelatihan.

Validasi konversi dilakukan terhadap 821 sampel tanpa adanya perbedaan label prediksi. Pengujian tambahan pada browser dilakukan menggunakan dua contoh masukan dan keduanya dinyatakan lulus.

## Catatan

AquaCheck AI dikembangkan sebagai prototipe akademik. Hasil prediksi tidak dapat dijadikan acuan langsung untuk menentukan keamanan air minum karena masih memiliki keterbatasan model dan belum melalui validasi eksternal.

Prototipe awal menggunakan Streamlit sebelum dikembangkan menjadi aplikasi web dengan inferensi ONNX. ChatGPT dan Google Antigravity digunakan sebagai alat bantu dalam pengembangan dan perbaikan kode.

---

Mini Project Kecerdasan Buatan  
Teknik Komputer  
Universitas Negeri Semarang  
2026
