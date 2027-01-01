import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("outputs/charts", exist_ok=True)
plt.rcParams["figure.dpi"] = 150

metrics = pd.read_csv("data/gold/brand_yearly_metrics.csv")
summary = pd.read_csv("data/gold/market_yearly_summary.csv")

# 1. Market growth trend
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(summary["year"].astype(str), summary["total_registrations"], color="#2563eb")
for i, v in enumerate(summary["total_registrations"]):
    ax.text(i, v, f"{v:,}", ha="center", va="bottom", fontsize=9)
ax.set_title("India EV Car Registrations by Year")
ax.set_ylabel("Registrations")
plt.tight_layout()
plt.savefig("outputs/charts/market_trend.png")
plt.close()

# 2. Top 10 brands 2026
top10 = metrics[metrics["year"] == 2026].nsmallest(10, "rank").sort_values("registrations")
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(top10["brand"], top10["registrations"], color="#16a34a")
for i, v in enumerate(top10["registrations"]):
    ax.text(v, i, f" {v:,}", va="center", fontsize=9)
ax.set_title("Top 10 EV Brands in India, 2026")
ax.set_xlabel("Registrations")
plt.tight_layout()
plt.savefig("outputs/charts/top10_2026.png")
plt.close()

# 3. Market share trend, top 5 brands of 2026
top5 = metrics[metrics["year"] == 2026].nsmallest(5, "rank")["brand"].tolist()
fig, ax = plt.subplots(figsize=(10, 5))
for brand in top5:
    d = metrics[metrics["brand"] == brand]
    ax.plot(d["year"], d["market_share_pct"], marker="o", label=brand)
ax.set_title("Market Share Trend, Top 5 Brands")
ax.set_ylabel("Market share %")
ax.set_xticks(sorted(metrics["year"].unique()))
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("outputs/charts/share_trend.png")
plt.close()

print("3 charts saved to outputs/charts/")