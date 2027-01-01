import pandas as pd

df = pd.read_csv("data/bronze/dim_ev_models.csv")

print("Rows, Columns:", df.shape)
print("\nFirst 5 rows:")
print(df.head())
print("\nNull values:")
print(df.isnull().sum())
print("\nDuplicate model_id:", df["model_id"].duplicated().sum())
print("\nModels per year:")
print(df["launch_year"].value_counts().sort_index())
print("\nModels per OEM:")
print(df["oem_clean"].value_counts())