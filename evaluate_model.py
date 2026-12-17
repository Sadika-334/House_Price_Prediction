import pandas as pd
import numpy as np
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

BASE = Path(__file__).resolve().parent

df = pd.read_csv(BASE / "estateiq_cleaned.csv")
model = joblib.load(BASE / "estateiq_model_v2.joblib")

numeric_features = [
    "area_sqft", "bhk", "bathrooms", "balcony"
]

categorical_features = [
    "area_type", "location", "Status", "Transaction",
    "Furnishing", "facing", "Car Parking", "Ownership"
]

features = numeric_features + categorical_features

X = df[features].copy()
y = np.log1p(df["price_in_rupees"].astype(float))

_, X_test, _, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

actual = np.expm1(y_test)
predicted = np.expm1(model.predict(X_test))

errors = np.abs(actual - predicted)
percentage_errors = errors / actual * 100

print("PREDICTION RELIABILITY")
print("Mean Absolute Error: ₹{:,.0f}".format(errors.mean()))
print("Median Absolute Error: ₹{:,.0f}".format(np.median(errors)))
print("R2 Score: {:.4f}".format(r2_score(actual, predicted)))

print("\nPREDICTIONS WITHIN ERROR LIMITS")
for limit in [10, 20, 30, 50]:
    percentage = (percentage_errors <= limit).mean() * 100
    print(f"Within {limit}% error: {percentage:.2f}%")

results = pd.DataFrame({
    "actual": actual,
    "predicted": predicted,
    "absolute_error": errors
})

results["price_group"] = pd.cut(
    results["actual"],
    bins=[0, 5000000, 10000000, 25000000, 100000000, float("inf")],
    labels=["Below 50 lakh", "50 lakh–1 crore",
            "1–2.5 crore", "2.5–10 crore", "Above 10 crore"]
)

print("\nERROR BY PROPERTY PRICE GROUP")
print(
    results.groupby("price_group", observed=False)
    .agg(
        properties=("actual", "count"),
        average_actual_price=("actual", "mean"),
        mean_absolute_error=("absolute_error", "mean")
    ).round(0).to_string()
)
