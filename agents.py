from src.loader import load_data
from src.forecasting import forecast_emissions
from src.risk_engine import detect_esg_risk
from src.explainable_ai import explain_forecast

def run_esg_ai():

    df = load_data()

    prediction = forecast_emissions(df)

    latest_emission = df["carbon_emission"].iloc[-1]
    latest_compliance = df["compliance_score"].iloc[-1]

    risk = detect_esg_risk(latest_emission, latest_compliance)

    explanation = explain_forecast(prediction)

    return df, prediction, risk, explanation