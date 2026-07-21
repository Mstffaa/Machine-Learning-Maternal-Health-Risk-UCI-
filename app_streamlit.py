"""
Aplikasi Streamlit -- Prediksi Risiko Kesehatan Maternal
Wajib (Soal 05), UAS Pembelajaran Mesin.

Menampilkan dashboard data, form input prediksi (memanggil backend FastAPI),
visualisasi metrik perbandingan model, dan penjelasan model.

Cara menjalankan (FastAPI harus sudah jalan di terminal terpisah):
    uvicorn api_fastapi:app --reload
    streamlit run app_streamlit.py
"""
import os

import pandas as pd
import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/predict"
API_HEALTH_URL = "http://127.0.0.1:8000/"
REPORTS_DIR = "reports"

st.set_page_config(page_title="Prediksi Risiko Kesehatan Maternal", page_icon="🩺", layout="wide")

st.title("🩺 Prediksi Risiko Kesehatan Maternal")
st.caption("UAS Pembelajaran Mesin -- KNN, Naive Bayes, SVM | Muhammad Mustofa (A11.2024.16010)")

# Status koneksi backend, ditampilkan di sidebar
with st.sidebar:
    st.subheader("Status Backend")
    try:
        r = requests.get(API_HEALTH_URL, timeout=2)
        if r.status_code == 200:
            st.success(f"Terhubung -- model: {r.json().get('model_loaded')}")
        else:
            st.error("Backend merespons tapi ada masalah.")
    except requests.exceptions.RequestException:
        st.error("Backend FastAPI belum aktif.")
        st.code("uvicorn api_fastapi:app --reload", language="bash")

tab_dashboard, tab_predict, tab_metrics, tab_about = st.tabs(
    ["📊 Dashboard Data", "🔮 Prediksi", "📈 Visualisasi Metrik", "ℹ️ Tentang Model"]
)

# =====================================================================
# TAB 1 -- Dashboard Data
# =====================================================================
with tab_dashboard:
    st.subheader("Ringkasan Dataset")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Data (setelah dedup)", "452")
    col2.metric("Fitur Prediktor", "8")
    col3.metric("Kelas Target", "3 (low / mid / high risk)")

    st.markdown("**8 fitur prediktor:** 6 fitur klinis asli (Age, SystolicBP, DiastolicBP, "
                "BS, BodyTemp, HeartRate) + 2 fitur turunan kardiovaskular (PulsePressure, MAP).")

    dist_path = os.path.join(REPORTS_DIR, "distribusi_kelas.png")
    outlier_path = os.path.join(REPORTS_DIR, "boxplot_outlier.png")
    c1, c2 = st.columns(2)
    with c1:
        if os.path.exists(dist_path):
            st.image(dist_path, caption="Distribusi Kelas Target")
        else:
            st.info("Grafik distribusi kelas belum ditemukan di reports/.")
    with c2:
        if os.path.exists(outlier_path):
            st.image(outlier_path, caption="Deteksi Outlier per Fitur")
        else:
            st.info("Grafik boxplot outlier belum ditemukan di reports/.")

# =====================================================================
# TAB 2 -- Form Prediksi
# =====================================================================

# Contoh pasien -- diambil dari baris ASLI dataset (bukan karangan), sudah diverifikasi
# terhadap model terlatih untuk menghasilkan prediksi yang jelas per kelas risiko.
CONTOH_PASIEN = {
    "-- Input Manual --": None,
    "🟢 Contoh A -- Low Risk": {
        "age": 35, "systolic_bp": 100, "diastolic_bp": 70,
        "blood_sugar": 7.0, "body_temp": 98.0, "heart_rate": 60,
    },
    "🟡 Contoh B -- Mid Risk": {
        "age": 23, "systolic_bp": 130, "diastolic_bp": 70,
        "blood_sugar": 7.01, "body_temp": 98.0, "heart_rate": 78,
    },
    "🔴 Contoh C -- High Risk": {
        "age": 29, "systolic_bp": 90, "diastolic_bp": 70,
        "blood_sugar": 10.0, "body_temp": 98.0, "heart_rate": 80,
    },
}


def _panggil_api(payload):
    """Panggil endpoint /predict dan simpan hasilnya di session_state."""
    try:
        resp = requests.post(API_URL, json=payload, timeout=5)
        resp.raise_for_status()
        st.session_state["hasil_prediksi"] = resp.json()
        st.session_state["error_prediksi"] = None
    except requests.exceptions.ConnectionError:
        st.session_state["hasil_prediksi"] = None
        st.session_state["error_prediksi"] = "connection"
    except Exception as e:
        st.session_state["hasil_prediksi"] = None
        st.session_state["error_prediksi"] = str(e)


def _pilih_contoh():
    """Callback saat memilih contoh pasien -- isi field & langsung prediksi."""
    data = CONTOH_PASIEN.get(st.session_state["pilihan_contoh"])
    if data is None:
        return
    for k, v in data.items():
        st.session_state[f"input_{k}"] = v
    _panggil_api(data)


with tab_predict:
    st.subheader("Form Input Data Pasien")
    st.caption(
        "Pilih data contoh untuk melihat hasil instan, atau masukkan nilai manual sendiri. "
        "PulsePressure & MAP dihitung otomatis di backend."
    )

    st.selectbox(
        "📋 Pilih Data Contoh (opsional)",
        list(CONTOH_PASIEN.keys()),
        key="pilihan_contoh",
        on_change=_pilih_contoh,
    )

    with st.form("form_prediksi"):
        c1, c2 = st.columns(2)
        with c1:
            age = st.number_input("Usia (tahun)", min_value=10, max_value=70, value=25, key="input_age")
            systolic_bp = st.number_input("Tekanan Darah Sistolik (mmHg)", min_value=70, max_value=180, value=120, key="input_systolic_bp")
            diastolic_bp = st.number_input("Tekanan Darah Diastolik (mmHg)", min_value=40, max_value=120, value=80, key="input_diastolic_bp")
            blood_sugar = st.number_input("Gula Darah (mmol/L)", min_value=3.0, max_value=25.0, value=7.5, key="input_blood_sugar")
        with c2:
            body_temp = st.number_input("Suhu Tubuh (°F)", min_value=95.0, max_value=105.0, value=98.0, key="input_body_temp")
            heart_rate = st.number_input("Detak Jantung (bpm)", min_value=40, max_value=120, value=75, key="input_heart_rate")
        submitted = st.form_submit_button("🔍 Prediksi Risiko")

    if submitted:
        payload = {
            "age": age, "systolic_bp": systolic_bp, "diastolic_bp": diastolic_bp,
            "blood_sugar": blood_sugar, "body_temp": body_temp, "heart_rate": heart_rate,
        }
        _panggil_api(payload)

    # Tampilkan hasil (baik dari contoh yang dipilih maupun dari submit manual)
    if st.session_state.get("error_prediksi") == "connection":
        st.error(
            "Tidak bisa terhubung ke backend FastAPI. Pastikan sudah dijalankan dengan "
            "perintah berikut di terminal terpisah:"
        )
        st.code("uvicorn api_fastapi:app --reload", language="bash")
    elif st.session_state.get("error_prediksi"):
        st.error(f"Terjadi kesalahan: {st.session_state['error_prediksi']}")
    elif st.session_state.get("hasil_prediksi"):
        result = st.session_state["hasil_prediksi"]
        risk = result["risk_level"]
        warna = {"low risk": "green", "mid risk": "orange", "high risk": "red"}.get(risk, "blue")
        st.markdown(f"### Hasil Prediksi: :{warna}[{risk.upper()}]")

        proba_df = pd.DataFrame(
            list(result["probabilities"].items()), columns=["Kelas", "Probabilitas"]
        )
        st.bar_chart(proba_df.set_index("Kelas"))

        st.caption(f"Model dipakai: {result['model_used']}")
        st.warning(result["disclaimer"])

# =====================================================================
# TAB 3 -- Visualisasi Metrik
# =====================================================================
with tab_metrics:
    st.subheader("Perbandingan Baseline vs Optimized")
    csv_path = os.path.join(REPORTS_DIR, "baseline_vs_optimized.csv")
    if os.path.exists(csv_path):
        df_compare = pd.read_csv(csv_path)
        st.dataframe(df_compare, use_container_width=True)
    else:
        st.info("File baseline_vs_optimized.csv belum ditemukan di reports/.")

    img_path = os.path.join(REPORTS_DIR, "perbandingan_baseline.png")
    if os.path.exists(img_path):
        st.image(img_path, caption="Perbandingan Metrik Semua Model (Baseline)")

    cm_path = os.path.join(REPORTS_DIR, "confusion_matrix_baseline.png")
    if os.path.exists(cm_path):
        st.image(cm_path, caption="Confusion Matrix Semua Model (Baseline)")

# =====================================================================
# TAB 4 -- Tentang Model
# =====================================================================
with tab_about:
    st.subheader("Tentang Model")
    st.markdown(
        """
        - **KNN**: mengklasifikasikan berdasarkan kemiripan (jarak) dengan data latih
          terdekat. Sensitif terhadap scaling fitur.
        - **Naive Bayes**: berbasis probabilitas, mengasumsikan independensi antar fitur.
          Cepat dan ringan secara komputasi.
        - **SVM**: mencari batas pemisah optimal antar kelas, unggul pada pola non-linear
          (kernel RBF). Model ini yang terpilih sebagai model terbaik pada project ini.

        Model terbaik dipilih berdasarkan kombinasi F1-score macro dan stabilitas
        cross-validation, bukan akurasi semata -- sesuai prinsip penilaian OBE pada
        mata kuliah ini.
        """
    )
    st.warning(
        "⚠️ Aplikasi ini HANYA berfungsi sebagai decision support (alat bantu skrining "
        "awal), BUKAN alat diagnosis medis atau pengambil keputusan klinis tunggal. "
        "Keputusan klinis akhir tetap berada di tangan tenaga kesehatan profesional."
    )
