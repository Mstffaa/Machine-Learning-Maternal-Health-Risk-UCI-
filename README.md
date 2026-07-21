# Optimasi Teknik Machine Learning dalam Klasifikasi Risiko Kesehatan Maternal

Project UAS mata kuliah Pembelajaran Mesin — klasifikasi tingkat risiko kesehatan ibu
hamil (**low risk / mid risk / high risk**) menggunakan KNN, Naive Bayes, dan SVM,
dengan optimasi hyperparameter tuning (GridSearchCV), feature selection (PCA), dan
penanganan class imbalance (SMOTE / SMOTE-ENN).

Project ini merupakan pengembangan dari project UTS pada mata kuliah yang sama,
dilanjutkan atas arahan dosen pengampu.

**Nama:** Muhammad Mustofa
**NIM:** A11.2024.16010

## Struktur Folder

```
uas-ml-A11.2024.16010-muhammad-mustofa/
├── data/                     # dataset mentah + hasil preprocessing + dokumentasi data
│   ├── Maternal Health Risk Data Set.csv
│   ├── maternal_health_preprocessed.csv
│   ├── data_dictionary.md
│   └── source_dataset.md
├── notebooks/
│   └── uas_ml_knn_nb_svm_optimization.ipynb
├── src/                      # kode modular (training, preprocessing, prediksi)
├── models/                   # model hasil training (.joblib)
├── reports/                  # hasil audit, grafik, tabel eksperimen
├── app_streamlit.py          # aplikasi UI/UX
├── api_fastapi.py            # backend service (bonus)
├── requirements.txt
├── README.md
├── presentation/
│   └── presentasi_uas_ml.pdf
└── report/
    └── laporan_uas_ml_kelulusan.pdf
```

## Cara Instalasi

```bash
pip install -r requirements.txt
```

## Cara Menjalankan

**1. Reproduksi eksperimen (notebook):**
```bash
jupyter notebook notebooks/uas_ml_knn_nb_svm_optimization.ipynb
```
Jalankan seluruh sel secara berurutan (Run All). Random seed sudah di-*fix* (42) sehingga
hasil dapat direproduksi persis sama di komputer mana pun.

**2. Menjalankan backend FastAPI:**
```bash
uvicorn api_fastapi:app --reload
```
Backend akan aktif di `http://127.0.0.1:8000`. Dokumentasi API otomatis tersedia di
`http://127.0.0.1:8000/docs`.

**3. Menjalankan aplikasi Streamlit** (di terminal terpisah, sementara FastAPI tetap jalan):
```bash
streamlit run app_streamlit.py
```

## Hasil Ringkas

Baseline majority-class classifier: **51,65%** akurasi (semua model wajib mengalahkan angka ini).

| Model | F1-Macro (Baseline) | F1-Macro (Optimized) | Balanced Accuracy (Optimized) |
|---|---|---|---|
| KNN | 0.5495 | 0.5511 | 0.5426 |
| Naive Bayes | 0.5630 | 0.5630 | 0.5642 |
| **SVM** | 0.5678 | **0.5975** | **0.6010** |

**Model terbaik: SVM** (setelah GridSearchCV, kernel RBF), dipilih berdasarkan F1-Macro
tertinggi dan stabilitas cross-validation (0.5936 ± 0.0355). Model disimpan sebagai
`models/best_student_graduation_model.joblib`.

> Catatan metodologis: performa di atas lebih rendah dibanding versi UTS project ini
> (yang sempat melaporkan ~78% akurasi) karena versi UAS ini memperbaiki *data leakage*
> — SMOTE dipindah dari sebelum ke sesudah train-test split. Angka ~55-60% ini justru
> konsisten dengan literatur pembanding (Islam et al., 2024 melaporkan performa serupa
> pada persoalan sejenis).

## Dataset

- **Sumber:** UCI Maternal Health Risk (lihat `data/source_dataset.md` untuk sitasi lengkap dan lisensi)
- **Fitur:** 8 fitur prediktor — 6 fitur klinis asli + 2 fitur turunan (PulsePressure, MAP). Deskripsi lengkap tiap kolom ada di `data/data_dictionary.md`
- **Jumlah data:** 1.014 baris (452 baris unik setelah penghapusan duplikat)

## Rujukan Ilmiah Utama

- Islam et al. (2024). *Predicting maternal risk level using machine learning models*. BMC Pregnancy and Childbirth. DOI: 10.1186/s12884-024-07030-9
- Sarker et al. (2025). *Predicting maternal health risk using PCA-enhanced XGBoost and SMOTE-ENN for improved healthcare outcomes*. Healthcare Analytics (Elsevier).

Daftar rujukan lengkap (minimal 8 paper) tercantum pada laporan akhir (`report/laporan_uas_ml_kelulusan.pdf`).

## Catatan Etika

Aplikasi ini **hanya berfungsi sebagai decision support** (alat bantu skrining awal),
bukan alat diagnosis medis atau pengambil keputusan klinis tunggal. Keputusan klinis
akhir tetap berada di tangan tenaga kesehatan profesional. Dataset yang digunakan
bersifat publik dan telah teranonimkan sejak sumbernya.
