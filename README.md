# EstateIQ – AI-Based House Price Prediction

🌐 **Live Website:** https://estateiq-tprm.onrender.com

💻 **GitHub Repository:** https://github.com/Sadika-334/House_Price_Prediction

EstateIQ is a machine-learning-based web application that estimates residential property prices using property characteristics and location information.

The platform provides an interactive dashboard, property price predictions, valuation reports, model insights, and information about the machine learning system.

## Features

- Modern and responsive web dashboard
- AI-based house price prediction
- Support for 12 property input features
- Estimated property price and price per square foot
- Property valuation reports
- Model evaluation metrics and visualizations
- Dataset and machine learning insights
- About and Contact pages

## Technology Stack

**Frontend**
- HTML5
- CSS3
- JavaScript
- Jinja2 Templates

**Backend**
- Python
- Flask

**Machine Learning and Data Processing**
- Scikit-learn
- Pandas
- NumPy
- Joblib

## Machine Learning Model

EstateIQ uses `HistGradientBoostingRegressor` with a log-transformed target variable.

The model uses 12 property features:

1. Area in square feet
2. Number of bedrooms (BHK)
3. Bathrooms
4. Balconies
5. Area type
6. Location
7. Property status
8. Transaction type
9. Furnishing
10. Facing
11. Car parking
12. Ownership

## Model Evaluation

| Metric | Value |
|---|---:|
| R² Score | 0.8789 |
| Mean Absolute Error | Rs. 1,306,661.31 |
| Root Mean Squared Error | Rs. 4,479,703.16 |
| Median Absolute Error | Rs. 371,562 |

The R² score represents model fit, not prediction accuracy. Actual property prices may differ from estimated values.

## Dataset

The project uses a cleaned dataset containing 173,200 property listing records.

The dataset contains property characteristics, location information, and advertised prices. These are listing prices, not independently verified completed sale prices.

## Project Structure

```text
House_Price_Prediction/
├── app.py
├── model.py
├── run_server.py
├── train_model.py
├── evaluate_model.py
├── prepare_dataset.py
├── requirements.txt
├── estateiq_model_v2.joblib
├── estateiq_cleaned.csv
├── indian_house_price_prediction_data.csv
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── predict.html
│   ├── result.html
│   ├── about.html
│   ├── insights.html
│   └── contact.html
├── static/
│   ├── style.css
│   └── script.js
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sadika-334/House_Price_Prediction.git
cd House_Price_Prediction
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python run_server.py
```

Open your browser:

```text
http://127.0.0.1:5000/
```

## Project Purpose

EstateIQ demonstrates how machine learning can support property price estimation through an interactive web application.

It is developed as an academic project to explore machine learning, data processing, Flask web development, and data visualization.

## Disclaimer

EstateIQ provides experimental estimates for educational and informational purposes. Predictions are not certified property valuations or guaranteed market prices.

## Author

**Shaik Sadika**

GitHub: https://github.com/Sadika-334
