import pandas as pd
import re

df = pd.read_csv("data/silver/fact_maker_yearly.csv")
df = df[~df["maker_raw"].str.contains("TEST", case=False, na=False)]

rules = [
    ("TATA", "Tata"),
    ("MAHINDRA", "Mahindra"),
    ("JSW MG", "MG"),
    ("MG MOTOR", "MG"),
    ("HYUNDAI", "Hyundai"),
    ("KIA", "Kia"),
    ("MARUTI", "Maruti Suzuki"),
    ("SUZUKI", "Maruti Suzuki"),
    ("BYD", "BYD"),
    ("VINFAST", "VinFast"),
    ("MERCEDES", "Mercedes-Benz"),
    ("DAIMLER", "Mercedes-Benz"),
    ("BMW", "BMW"),
    ("AUDI", "Audi"),
    ("VOLVO", "Volvo"),
    ("PORSCHE", "Porsche"),
    ("TESLA", "Tesla"),
    ("JAGUAR", "Jaguar Land Rover"),
    ("LAND ROVER", "Jaguar Land Rover"),
    ("ROLLS", "Rolls-Royce"),
    ("LOTUS", "Lotus"),
    ("HONDA", "Honda"),
    ("NISSAN", "Nissan"),
    ("RENAULT", "Renault"),
    ("GENERAL MOTORS", "General Motors"),
    ("FORD", "Ford"),
    ("VOLKSWAGEN", "Volkswagen"),
    ("SKODA", "Skoda"),
    ("TOYOTA", "Toyota"),
    ("LEXUS", "Lexus"),
    ("MINI", "Mini"),
    ("LAMBORGHINI", "Lamborghini"),
    ("FERRARI", "Ferrari"),
    ("BENTLEY", "Bentley"),
    ("ASTON", "Aston Martin"),
    ("MASERATI", "Maserati"),
    ("MCLAREN", "McLaren"),
]

def to_brand(name):
    upper = str(name).upper()
    for keyword, brand in rules:
        if keyword in upper:
            return brand
    clean = re.sub(r"\(.*?\)", "", upper)
    clean = re.sub(r"\b(PVT|PRIVATE|LTD|LIMITED|INDIA|MOTOR|MOTORS|COMPANY|CORPORATION)\b", "", clean)
    return clean.strip().title()

df["brand"] = df["maker_raw"].apply(to_brand)

fact = df.groupby(["year", "brand"], as_index=False)["registrations"].sum()
fact = fact.sort_values(["year", "registrations"], ascending=[True, False])

fact.to_csv("data/silver/fact_brand_yearly.csv", index=False)
fact.to_parquet("data/silver/fact_brand_yearly.parquet", index=False)

print("Brands:", fact["brand"].nunique())
print(fact.groupby("brand")["registrations"].sum().sort_values(ascending=False).head(20))
print("Saved to data/silver/fact_brand_yearly.csv")