# Data Dictionary — Maternal Health Risk Dataset

Dokumen ini menjelaskan setiap kolom yang digunakan dalam project klasifikasi risiko
kesehatan maternal, termasuk 2 fitur turunan (*engineered features*) yang ditambahkan
untuk memenuhi syarat minimal 8 fitur prediktor.

## Fitur Prediktor Asli (dari dataset sumber)

| Kolom | Tipe Data | Satuan | Rentang (dataset) | Deskripsi |
|---|---|---|---|---|
| `Age` | Integer | Tahun | 10 – 70 | Usia pasien saat pengukuran dilakukan. |
| `SystolicBP` | Integer | mmHg | 70 – 160 | Tekanan darah sistolik (tekanan saat jantung memompa darah). |
| `DiastolicBP` | Integer | mmHg | 49 – 100 | Tekanan darah diastolik (tekanan saat jantung relaksasi antar detak). |
| `BS` | Float | mmol/L | 6.0 – 19.0 | Kadar gula darah (blood sugar) puasa/sewaktu. |
| `BodyTemp` | Float | °Fahrenheit | 98 – 103 | Suhu tubuh pasien. |
| `HeartRate` | Integer | bpm (beat per minute) | 7 – 90 | Detak jantung per menit (nilai 7 pada dataset asli merupakan anomali/outlier yang ditangani pada tahap preprocessing). |

## Fitur Turunan / Engineered Features (ditambahkan untuk project ini)

| Kolom | Formula | Satuan | Deskripsi & Justifikasi Klinis |
|---|---|---|---|
| `PulsePressure` | `SystolicBP - DiastolicBP` | mmHg | Selisih tekanan sistolik dan diastolik. Tekanan nadi yang melebar merupakan salah satu indikator kardiovaskular yang berasosiasi dengan risiko preeklampsia pada kehamilan. |
| `MAP` (Mean Arterial Pressure) | `DiastolicBP + (PulsePressure / 3)` | mmHg | Rata-rata tekanan arteri sepanjang siklus jantung. MAP tinggi (umumnya >100–105 mmHg) merupakan indikator baku dalam skrining hipertensi kehamilan. |

> Catatan: kedua fitur turunan ini secara matematis berkorelasi tinggi dengan
> `SystolicBP`/`DiastolicBP` (lihat heatmap korelasi pada notebook, Soal 03). Hal ini
> disebutkan secara eksplisit sebagai kesadaran multikolinearitas, dan dipertimbangkan
> ulang pada eksperimen feature selection/PCA di Soal 04.

## Variabel Target

| Kolom | Tipe Data | Nilai | Deskripsi |
|---|---|---|---|
| `RiskLevel` | Kategorikal (3 kelas) | `low risk`, `mid risk`, `high risk` | Tingkat risiko kesehatan kehamilan, ditentukan oleh tenaga medis berdasarkan kombinasi indikator klinis di atas. Di-encode menjadi `0`, `1`, `2` secara berurutan pada tahap preprocessing. |

## Ringkasan Dataset

- Jumlah baris awal: **1.014**
- Jumlah baris setelah penghapusan duplikat: **452** (562 baris duplikat dihapus)
- Jumlah fitur prediktor: **8** (6 asli + 2 turunan)
- Tidak ada missing value pada dataset sumber
- Tidak ada kolom identitas pasien (nama, ID, alamat) — dataset sudah teranonimkan sejak sumbernya
