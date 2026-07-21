import pandas as pd
from ml_core import load_model

model = load_model("models/best_model.joblib")

def predict(input_data):
    df = pd.DataFrame([input_data])
    return model.predict(df)