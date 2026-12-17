# EstateIQ – AI-Powered House Price Prediction

EstateIQ is a machine-learning-based web application that estimates residential property prices using property characteristics and location information.

## Features

- Modern responsive dashboard
- AI-powered house price prediction
- 12 property input features
- Estimated price and price per square foot
- Property valuation reports
- Model evaluation charts and insights
- About and Contact pages

## Technology Stack

- Python
- Flask
- HTML5, CSS3 and JavaScript
- Pandas and NumPy
- Scikit-learn
- Joblib

## Machine Learning

EstateIQ uses HistGradientBoostingRegressor with a log-transformed target variable.

## Model Evaluation

| Metric | Value |
|---|---:|
| R2 Score | 0.8789 |
| MAE | Rs. 1,306,661.31 |
| RMSE | Rs. 4,479,703.16 |
| Median Absolute Error | Rs. 371,562 |

R2 is a goodness-of-fit metric, not prediction accuracy.

## Dataset

The cleaned dataset contains 173,200 property listing records. These are advertised listing prices, not independently verified completed sales.

## Installation

1. Clone the repository:

   git clone https://github.com/Sadika-334/House_Price_Prediction.git

2. Enter the project folder:

   cd House_Price_Prediction

3. Create a virtual environment:

   python -m venv venv

4. Activate it in Windows PowerShell:

   .\venv\Scripts\Activate.ps1

5. Install dependencies:

   pip install -r requirements.txt

6. Start the application:

   python run_server.py

7. Open http://127.0.0.1:5000/

## Project Structure

- app.py – Flask application
- model.py – Prediction logic
- run_server.py – Application launcher
- train_model.py – Model training
- evaluate_model.py – Model evaluation
- prepare_dataset.py – Dataset preparation
- templates/ – HTML pages
- static/ – CSS and JavaScript
- estateiq_model_v2.joblib – Trained model
- estateiq_cleaned.csv – Cleaned dataset

## Disclaimer

EstateIQ provides experimental estimates for educational and informational purposes. Predictions are not certified property valuations or guaranteed market prices.

## Author

Shaik Sadika

GitHub: https://github.com/Sadika-334
