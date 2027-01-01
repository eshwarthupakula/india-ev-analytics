import pandas as pd

df = pd.read_csv("data/bronze/dim_ev_models.csv")

# Clean text
df["oem_clean"] = df["oem_clean"].str.strip()
df["model_name"] = df["model_name"].str.strip()
df["segment"] = df["segment"].str.strip()

# Remove duplicates
df = df.drop_duplicates(subset=["model_id"])

# Add era
def get_era(year):
    if year <= 2013:
        return "Early Pioneers"
    elif year <= 2019:
        return "First Wave"
    elif year <= 2023:
        return "Mass Market"
    else:
        return "Born Electric Boom"

df["era"] = df["launch_year"].apply(get_era)

# Add price category
def get_price_category(price):
    if price < 15:
        return "Budget"
    elif price < 30:
        return "Mid Range"
    elif price < 60:
        return "Premium"
    else:
        return "Luxury"

df["price_category"] = df["price_lakh"].apply(get_price_category)

# Sort by launch year
df = df.sort_values(["launch_year", "oem_clean"])

# Save to Silver
df.to_csv("data/silver/dim_ev_models_clean.csv", index=False)
df.to_parquet("data/silver/dim_ev_models_clean.parquet", index=False)

print("Clean rows:", len(df))
print(df["era"].value_counts())
print(df["price_category"].value_counts())
print("Saved to data/silver/")