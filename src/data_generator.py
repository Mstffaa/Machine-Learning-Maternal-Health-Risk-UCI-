import pandas as pd

def load_dataset(path):
    """
    Membaca dataset Maternal Health.
    """
    return pd.read_csv(path)