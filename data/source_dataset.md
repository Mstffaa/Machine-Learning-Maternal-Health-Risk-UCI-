# Source Dataset — Maternal Health Risk

## Sumber Data

- **Nama dataset:** Maternal Health Risk Data Set
- **Repositori:** UCI Machine Learning Repository
- **Link:** https://archive.ics.uci.edu/dataset/863/maternal+health+risk
- **DOI:** https://doi.org/10.24432/C5DP5D
- **Cara mengambil data (opsional, via package Python):**
  ```python
  from ucimlrepo import fetch_ucirepo
  maternal_health_risk = fetch_ucirepo(id=863)
  X = maternal_health_risk.data.features
  y = maternal_health_risk.data.targets
  ```
  Atau unduh langsung file CSV `Maternal Health Risk Data Set.csv` dan letakkan di folder `data/`.

## Sitasi Asal Dataset

Ahmed, M. (2020). *Maternal Health Risk* [Dataset]. UCI Machine Learning Repository.
https://doi.org/10.24432/C5DP5D

Ahmed, M., Kashem, M.A., Rahman, M., Khatun, S. (2020). *Review and Analysis of Risk
Factor of Maternal Health in Remote Area Using the Internet of Things (IoT)*. Dalam:
InECCE2019, Lecture Notes in Electrical Engineering, vol. 632. Springer, Singapore.

## Metode Pengumpulan Data (oleh penyedia dataset asli)

Data dikumpulkan dari berbagai rumah sakit, klinik komunitas, dan layanan kesehatan
maternal di wilayah pedesaan Bangladesh, menggunakan sistem pemantauan risiko berbasis
IoT (Internet of Things).

## Lisensi

Dataset ini dirilis di bawah lisensi **Creative Commons Attribution 4.0 International
(CC BY 4.0)**, yang mengizinkan penggunaan dan adaptasi untuk tujuan apa pun selama
atribusi/sitasi yang sesuai dicantumkan (sudah dipenuhi pada bagian sitasi di atas).

## Batasan Penggunaan Data (untuk project ini)

1. Dataset bersifat publik dan telah teranonimkan sejak sumbernya — tidak memuat nama,
   alamat, atau identitas pribadi pasien.
2. Data digunakan **murni untuk kepentingan akademik** (tugas UAS mata kuliah Pembelajaran
   Mesin), bukan untuk keperluan komersial.
3. Model yang dihasilkan dari data ini **hanya berfungsi sebagai decision support**
   (alat bantu skrining awal), bukan sebagai alat diagnosis medis atau pengambil
   keputusan klinis tunggal. Keputusan klinis akhir tetap berada pada tenaga kesehatan
   profesional.
4. Jika di kemudian hari project ini dikembangkan dengan data institusi/klinis lain
   (bukan dataset publik ini), wajib dilakukan anonimisasi/masking identitas dan
   diperoleh persetujuan penggunaan data (informed consent/izin institusi) terlebih
   dahulu sebelum data diproses.
5. Karena berasal dari populasi pedesaan Bangladesh, model berpotensi tidak
   sepenuhnya representatif untuk populasi lain — keterbatasan ini dicantumkan secara
   eksplisit pada bagian kesimpulan laporan akhir.
