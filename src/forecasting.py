import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

def forecast_expenses(df):
    df = df.sort_values("date")
    df = df.set_index("date")

    ts = df['amount'].resample('ME').sum()

    if len(ts) < 5:
        return "Not enough data to forecast"

    model = ARIMA(ts, order=(1,1,1))
    model_fit = model.fit()

    forecast = model_fit.forecast(steps=3)
    return forecast