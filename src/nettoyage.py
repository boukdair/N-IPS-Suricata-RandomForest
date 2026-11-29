import pandas as pd

df = pd.read_csv("dataset.csv")

# Suppression des valeurs manquantes et des doublons
df = df.dropna()
df = df.drop_duplicates()

df.to_csv("dataset_clean.csv", index=False)

print("Dataset nettoyé :", len(df))
