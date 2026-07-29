import pandas as pd
import os

folder = "data/raw"

for file in os.listdir(folder):
    if file.endswith(".csv"):
        path = os.path.join(folder, file)
        df = pd.read_csv(path, engine="python", on_bad_lines="skip")

        print("=" * 50)
        print("File:", file)
        print("Shape:", df.shape)
        print("Data Types:")
        print(df.dtypes)
        print("First 5 Rows:")
        print(df.head())