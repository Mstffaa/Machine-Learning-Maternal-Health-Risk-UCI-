
import os
from contextlib import asynccontextmanager

import joblib
import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

MODELS_DIR = "models"
LABEL_MAP = {0: "low risk", 1: "mid risk", 2: "high risk"}

# Beberapa nama terbaik
KANDIDAT_MODEL = [
    "best_student_graduation_model.joblib",
    "best_model.joblib",
]

state = {"model": None, "scaler": None, "model_name": None}


def _load_artifact(candidates, folder):
    for name in candidates:
        path = os.path.join(folder, name)
        if os.path.exists(path):
            return joblib.load(path), name
    raise FileNotFoundError(
        f"Tidak ditemukan file model di antara {candidates} pada folder '{folder}'."
    )


@asynccontextmanager
async def lifespan(app: FastAPI):
    state["model"], state["model_name"] = _load_artifact(KANDIDAT_MODEL, MODELS_DIR)
    state["scaler"] = joblib.load(os.path.join(MODELS_DIR, "scaler.joblib"))
    print(f"[startup] Model dimuat: {state['model_name']} ({type(state['model']).__name__})")
    yield
    state.clear()


app = FastAPI(
    title="API Prediksi Risiko Kesehatan Maternal",
    description=(
        "Backend service (bonus) untuk UAS Pembelajaran Mesin -- KNN / Naive Bayes / SVM. "
        "HANYA untuk decision support, bukan alat diagnosis medis."
    ),
    version="1.0.0",
    lifespan=lifespan,
)


class PatientInput(BaseModel):
    age: float = Field(..., ge=10, le=70, description="Usia (tahun)")
    systolic_bp: float = Field(..., ge=70, le=180, description="Tekanan darah sistolik (mmHg)")
    diastolic_bp: float = Field(..., ge=40, le=120, description="Tekanan darah diastolik (mmHg)")
    blood_sugar: float = Field(..., ge=3, le=25, description="Kadar gula darah (mmol/L)")
    body_temp: float = Field(..., ge=95, le=105, description="Suhu tubuh (Fahrenheit)")
    heart_rate: float = Field(..., ge=40, le=120, description="Detak jantung (bpm)")

    model_config = {
        "json_schema_extra": {
            "example": {
                "age": 25, "systolic_bp": 130, "diastolic_bp": 80,
                "blood_sugar": 15, "body_temp": 98, "heart_rate": 86,
            }
        }
    }


class PredictionOutput(BaseModel):
    risk_level: str
    probabilities: dict
    model_used: str
    disclaimer: str


import pandas as pd

FITUR_URUTAN = ["Age", "SystolicBP", "DiastolicBP", "BS", "BodyTemp", "HeartRate",
                "PulsePressure", "MAP"]


def build_feature_vector(data: PatientInput) -> pd.DataFrame:
    """Susun 8 fitur sesuai urutan & nama kolom saat training: 6 fitur asli + 2 fitur
    turunan (PulsePressure, MAP) dihitung otomatis dari input mentah pengguna."""
    pulse_pressure = data.systolic_bp - data.diastolic_bp
    map_value = data.diastolic_bp + pulse_pressure / 3
    row = [[
        data.age, data.systolic_bp, data.diastolic_bp, data.blood_sugar,
        data.body_temp, data.heart_rate, pulse_pressure, map_value,
    ]]
    return pd.DataFrame(row, columns=FITUR_URUTAN)


@app.get("/")
def health_check():
    return {"status": "ok", "model_loaded": state["model_name"]}


@app.post("/predict", response_model=PredictionOutput)
def predict(data: PatientInput):
    model, scaler = state["model"], state["scaler"]
    if model is None or scaler is None:
        raise HTTPException(status_code=503, detail="Model belum siap dimuat.")

    X_raw = build_feature_vector(data)
    X_scaled = pd.DataFrame(scaler.transform(X_raw), columns=FITUR_URUTAN)

    if hasattr(model, "predict_proba"):
        # Pakai argmax dari predict_proba agar KONSISTEN dengan probabilitas yang
        # ditampilkan ke pengguna. Catatan teknis: SVC(probability=True) memakai
        # Platt scaling untuk predict_proba, yang kadang sedikit tidak selaras
        # dengan keputusan predict() bawaan (berbasis decision_function OvO) --
        # argmax(predict_proba) adalah pendekatan yang lebih konsisten untuk
        # ditampilkan bersamaan dengan probabilitasnya.
        proba = model.predict_proba(X_scaled)[0]
        pred_class = int(np.argmax(proba))
        probabilities = {LABEL_MAP[i]: round(float(p), 4) for i, p in enumerate(proba)}
    else:
        pred_class = int(model.predict(X_scaled)[0])
        probabilities = {LABEL_MAP[pred_class]: 1.0}

    risk_level = LABEL_MAP[pred_class]

    return PredictionOutput(
        risk_level=risk_level,
        probabilities=probabilities,
        model_used=f"{state['model_name']} ({type(model).__name__})",
        disclaimer=(
            "Hasil ini HANYA berfungsi sebagai decision support / alat bantu skrining awal, "
            "BUKAN alat diagnosis medis atau pengambil keputusan klinis tunggal."
        ),
    )
