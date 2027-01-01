import pandas as pd
import os

df = pd.read_csv("data/silver/fact_brand_yearly.csv")

# Market share
year_total = df.groupby("year")["registrations"].transform("sum")
df["market_share_pct"] = (df["registrations"] / year_total * 100).round(2)

# Rank per year
df["rank"] = df.groupby("year")["registrations"].rank(ascending=False, method="dense").astype(int)

# YoY growth per brand
df = df.sort_values(["brand", "year"])
df["prev_year_reg"] = df.groupby("brand")["registrations"].shift(1)
df["yoy_growth_pct"] = ((df["registrations"] - df["prev_year_reg"]) / df["prev_year_reg"] * 100).round(2)

# Cumulative
df["cumulative_reg"] = df.groupby("brand")["registrations"].cumsum()

df = df.sort_values(["year", "rank"])
os.makedirs("data/gold", exist_ok=True)
df.to_csv("data/gold/brand_yearly_metrics.csv", index=False)
df.to_parquet("data/gold/brand_yearly_metrics.parquet", index=False)

# Yearly market summary
summary = df.groupby("year").agg(
    total_registrations=("registrations", "sum"),
    active_brands=("brand", "nunique"),
).reset_index()
summary["market_growth_pct"] = summary["total_registrations"].pct_change().mul(100).round(2)
summary.to_csv("data/gold/market_yearly_summary.csv", index=False)

print(summary.to_string(index=False))
print("\nTop brands 2026:")
print(df[df["year"] == 2026].head(10)[["rank", "brand", "registrations", "market_share_pct", "yoy_growth_pct"]].to_string(index=False))
print("\nSaved to data/gold/")