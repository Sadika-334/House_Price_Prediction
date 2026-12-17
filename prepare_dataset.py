import pandas as pd
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent
SOURCE = Path.home() / "Downloads" / "house_prices.csv"
OUTPUT = BASE / "estateiq_cleaned.csv"

df = pd.read_csv(SOURCE)

def parse_price(value):
    match = re.search(
        r"([\d,.]+)\s*(lac|lakh|cr|crore)",
        str(value).lower()
    )
    if not match:
        return None

    number = float(match.group(1).replace(",", ""))

    if match.group(2) in ["cr", "crore"]:
        return number * 10000000

    return number * 100000


def parse_area(value):
    match = re.search(r"([\d,.]+)", str(value))
    if match:
        return float(match.group(1).replace(",", ""))
    return None


def parse_number(value):
    match = re.search(r"\d+", str(value))
    return int(match.group()) if match else None


# Convert price and area
df["price_in_rupees"] = df["Amount(in rupees)"].apply(parse_price)
df["carpet_area"] = df["Carpet Area"].apply(parse_area)
df["super_area"] = df["Super Area"].apply(parse_area)

df["area_sqft"] = df["carpet_area"].fillna(df["super_area"])

df["area_type"] = df["carpet_area"].notna().map({
    True: "Carpet Area",
    False: "Super Area"
})

# Extract BHK from title
df["bhk"] = pd.to_numeric(
    df["Title"].str.extract(
        r"(\d+)\s*BHK",
        flags=re.IGNORECASE
    )[0],
    errors="coerce"
)

# Convert numeric property details
df["bathrooms"] = df["Bathroom"].apply(parse_number)
df["balcony"] = df["Balcony"].apply(parse_number)

# Prepare location and categorical fields
df["location"] = df["location"].astype(str).str.strip().str.lower()

categorical_columns = [
    "Status",
    "Transaction",
    "Furnishing",
    "facing",
    "Car Parking",
    "Ownership"
]

for col in categorical_columns:
    df[col] = df[col].fillna("Unknown").astype(str).str.strip()

# Apply documented cleaning rules
valid = (
    df["price_in_rupees"].between(100000, 1000000000)
    & df["area_sqft"].between(100, 10000)
    & df["bhk"].between(1, 10)
    & df["location"].ne("")
)

clean = df.loc[valid].copy()

# Select useful model and analysis columns
columns = [
    "price_in_rupees",
    "area_sqft",
    "area_type",
    "bhk",
    "location",
    "bathrooms",
    "balcony",
    "Status",
    "Transaction",
    "Furnishing",
    "facing",
    "Car Parking",
    "Ownership"
]

clean = clean[columns]

# Save the cleaned dataset
clean.to_csv(OUTPUT, index=False)

print("\nESTATEIQ DATASET CREATED SUCCESSFULLY")
print("Output:", OUTPUT)
print("Original records:", len(df))
print("Cleaned records:", len(clean))
print("Removed records:", len(df) - len(clean))
print("Retention rate:", round(len(clean) / len(df) * 100, 2), "%")

print("\nCLEANED DATASET SHAPE:")
print(clean.shape)

print("\nMISSING VALUES:")
print(clean.isnull().sum().to_string())

print("\nFIRST 5 CLEANED RECORDS:")
print(clean.head().to_string(index=False))

print("\nPRICE SUMMARY:")
print(clean["price_in_rupees"].describe())

print("\nAREA SUMMARY:")
print(clean["area_sqft"].describe())
