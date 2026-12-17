
import os

from flask import (
    Flask, render_template, request,
    flash, redirect, url_for
)

from model import (
    predict_house_price,
    get_model_information
)

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "local-development-only-key")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict")
def predict():
    return render_template("predict.html")


@app.route("/result", methods=["POST"])
def result():

    try:
        # Collect all property details.
        house = {
            "area_sqft": float(request.form["area_sqft"]),
            "bhk": int(request.form["bhk"]),
            "bathrooms": int(request.form["bathrooms"]),
            "balcony": int(request.form["balcony"]),

            "area_type": request.form["area_type"],
            "location": request.form["location"].strip(),
            "Status": request.form["Status"],
            "Transaction": request.form["Transaction"],
            "Furnishing": request.form["Furnishing"],
            "facing": request.form["facing"],
            "Car Parking": request.form["Car Parking"],
            "Ownership": request.form["Ownership"]
        }

        # Basic text validation.
        for field in [
            "location", "area_type", "Status",
            "Transaction", "Furnishing", "facing",
            "Car Parking", "Ownership"
        ]:
            if not house[field]:
                raise ValueError(
                    f"Please provide {field}."
                )

        # Generate estimate.
        price = predict_house_price(house)

        price_per_sqft = (
            price / house["area_sqft"]
        )

        return render_template(
            "result.html",
            house=house,
            price=price,
            price_per_sqft=price_per_sqft
        )

    except (ValueError, KeyError) as error:

        flash(str(error), "error")
        return redirect(url_for("predict"))

    except Exception:

        app.logger.exception(
            "EstateIQ prediction error"
        )

        flash(
            "Something went wrong while generating "
            "your estimate. Please try again.",
            "error"
        )

        return redirect(url_for("predict"))


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/insights")
def insights():

    information = get_model_information()

    return render_template(
        "insights.html",
        information=information
    )


@app.route("/contact")
def contact():
    return render_template("contact.html")


if __name__ == "__main__":
    app.run(debug=True)

