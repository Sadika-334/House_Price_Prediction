import pandas as pd
import numpy as np
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OrdinalEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

BASE = Path(__file__).resolve().parent

DATA_PATH = BASE / "estateiq_cleaned.csv"
MODEL_PATH = BASE / "estateiq_model_v2.joblib"

df = pd.read_csv(DATA_PATH)

# Features used by the model
numeric_features = [
    "area_sqft",
    "bhk",
    "bathrooms",
    "balcony"
]

categorical_features = [
    "area_type",
    "location",
    "Status",
    "Transaction",
    "Furnishing",
    "facing",
    "Car Parking",
    "Ownership"
]

features = numeric_features + categorical_features
target = "price_in_rupees"

X = df[features].copy()
y = np.log1p(df[target].astype(float))

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# Numerical preprocessing
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median"))
])

# Categorical preprocessing
categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OrdinalEncoder(
        handle_unknown="use_encoded_value",
        unknown_value=-1,
        dtype=np.float64
    ))
])

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features)
    ]
)

# Categorical feature positions after preprocessing
categorical_positions = list(
    range(len(numeric_features), len(features))
)

model = HistGradientBoostingRegressor(
    max_iter=250,
    learning_rate=0.08,
    max_leaf_nodes=31,
    l2_regularization=1.0,
    categorical_features=categorical_positions,
    random_state=42
)

pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("regressor", model)
])

print("Training EstateIQ model...")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))

pipeline.fit(X_train, y_train)

# Predictions in original rupees
predicted_log = pipeline.predict(X_test)
predictions = np.expm1(predicted_log)

actual = np.expm1(y_test)

# Evaluation metrics
mae = mean_absolute_error(actual, predictions)
rmse = np.sqrt(mean_squared_error(actual, predictions))
r2 = r2_score(actual, predictions)

# Median baseline
baseline_prediction = np.full(
    len(actual),
    np.median(np.expm1(y_train))
)

baseline_mae = mean_absolute_error(
    actual,
    baseline_prediction
)

# Save the new model separately
joblib.dump(pipeline, MODEL_PATH)

print("\nMODEL TRAINING COMPLETED")
print("Saved model:", MODEL_PATH)

print("\nMODEL PERFORMANCE")
print("MAE: ₹{:,.2f}".format(mae))
print("RMSE: ₹{:,.2f}".format(rmse))
print("R2 Score: {:.4f}".format(r2))

print("\nMEDIAN BASELINE")
print("Baseline MAE: ₹{:,.2f}".format(baseline_mae))

print("\nMAE IMPROVEMENT OVER BASELINE:")
print("{:.2f}%".format(
    (baseline_mae - mae) / baseline_mae * 100
))

print("\nSAMPLE PREDICTIONS")
for actual_price, predicted_price in zip(
    actual.iloc[:10],
    predictions[:10]
):
    print(
        "Actual: ₹{:,.0f} | Predicted: ₹{:,.0f}".format(
            actual_price,
            predicted_price
        )
    )
