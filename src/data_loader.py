
import pandas as pd
import os

DATA_DIR = "data"

def load_data(filename):
    file_path = os.path.join(DATA_DIR, filename)

    if not os.path.exists(file_path):
        return None

    if filename.endswith(".csv"):
        return pd.read_csv(file_path)

    elif filename.endswith(".xlsx"):
        return pd.read_excel(file_path)

    return None
