import pandas as pd

all_data = []

for year in range(2013, 2027):
    path = f"data/bronze/vahan_maker_fuel_{year}.xlsx"
    df = pd.read_excel(path, header=None)

    title = str(df.iloc[0, 0])
    if str(year) not in title:
        print("WARNING", year, "file title:", title)

    # Maker = column 1, TOTAL = last column
    df = df.iloc[4:, [1, -1]]
    df.columns = ["maker_raw", "registrations"]

    df["maker_raw"] = df["maker_raw"].astype(str).str.replace("\xa0", " ").str.strip()
    df["registrations"] = df["registrations"].astype(str).str.replace(",", "", regex=False)
    df["registrations"] = pd.to_numeric(df["registrations"], errors="coerce")
    df["year"] = year

    df = df.dropna(subset=["registrations"])
    df = df[~df["maker_raw"].str.contains("TOTAL", case=False, na=False)]
    df = df[df["maker_raw"] != "nan"]
    df = df[df["registrations"] > 0]

    all_data.append(df)
    print(year, len(df), int(df["registrations"].sum()))

fact = pd.concat(all_data, ignore_index=True)
fact["registrations"] = fact["registrations"].astype(int)
fact = fact[["year", "maker_raw", "registrations"]]
fact = fact.sort_values(["year", "registrations"], ascending=[True, False])

fact.to_csv("data/silver/fact_maker_yearly.csv", index=False)
fact.to_parquet("data/silver/fact_maker_yearly.parquet", index=False)

print("\nTotal rows:", len(fact))
print(fact.groupby("year")["registrations"].sum())
print("Saved to data/silver/")