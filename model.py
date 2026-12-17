
from pathlib import Path

import joblib
import numpy as np
import pandas as pd


# ==========================================
# ESTATEIQ V2 MODEL CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "estateiq_model_v2.joblib"
DATASET_PATH = BASE_DIR / "estateiq_cleaned.csv"

NUMERIC_FEATURES = [
    "area_sqft",
    "bhk",
    "bathrooms",
    "balcony"
]

CATEGORICAL_FEATURES = [
    "area_type",
    "location",
    "Status",
    "Transaction",
    "Furnishing",
    "facing",
    "Car Parking",
    "Ownership"
]

FEATURES = NUMERIC_FEATURES + CATEGORICAL_FEATURES

TOTAL_RECORDS = 173200

# Load the already-trained V2 model.
if not MODEL_PATH.exists():
    raise FileNotFoundError(
        "estateiq_model_v2.joblib not found. "
        "Please train the V2 model first."
    )

model = joblib.load(MODEL_PATH)


# ==========================================
# PREDICT PROPERTY PRICE
# ==========================================

def predict_house_price(house_details):

    try:
        input_data = pd.DataFrame(
            [house_details],
            columns=FEATURES
        )

        for column in NUMERIC_FEATURES:
            input_data[column] = pd.to_numeric(
                input_data[column],
                errors="raise"
            )

        for column in CATEGORICAL_FEATURES:
            input_data[column] = (
                input_data[column]
                .astype(str)
                .str.strip()
            )

        # Validate numerical values.
        if not 100 <= input_data.loc[0, "area_sqft"] <= 10000:
            raise ValueError(
                "Property area must be between 100 and 10,000 sq. ft."
            )

        if not 1 <= input_data.loc[0, "bhk"] <= 10:
            raise ValueError(
                "Bedrooms (BHK) must be between 1 and 10."
            )

        if not 1 <= input_data.loc[0, "bathrooms"] <= 20:
            raise ValueError(
                "Bathrooms must be between 1 and 20."
            )

        if not 0 <= input_data.loc[0, "balcony"] <= 20:
            raise ValueError(
                "Balconies must be between 0 and 20."
            )

        # Model predicts log-transformed price.
        predicted_log_price = float(
            model.predict(input_data)[0]
        )

        # Convert back to rupees.
        predicted_price = float(
            np.expm1(predicted_log_price)
        )

        if (
            not np.isfinite(predicted_price)
            or predicted_price <= 0
        ):
            raise ValueError(
                "The model could not generate a valid estimate."
            )

        return predicted_price

    except (ValueError, TypeError, KeyError):
        raise

    except Exception as error:
        raise RuntimeError(
            "Property prediction failed."
        ) from error


# ==========================================
# MODEL INFORMATION FOR INSIGHTS PAGE
# ==========================================

def get_model_information():

    return {
        "algorithm": "HistGradientBoosting Regressor",
        "training_records": 138560,
        "testing_records": 34640,
        "total_records": TOTAL_RECORDS,
        "features": len(FEATURES),
        "target": "Estimated Listing Price (INR)",
        "dataset": "EstateIQ Cleaned Property Listings Dataset",
        "mae": 1306661.31,
        "rmse": 4479703.16,
        "r2": 0.8789,
        "median_absolute_error": 371562,
        "within_10_percent": 70.03,
        "within_20_percent": 81.27,
        "within_30_percent": 88.10,
        "within_50_percent": 95.54
    }
