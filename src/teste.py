import pandas as pd
import os

CSV_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "microdados.csv")
CSV_PATH = os.path.abspath(CSV_PATH)

df = pd.read_csv(CSV_PATH, sep=";", encoding="latin1", dtype=str)

print(df.head())
