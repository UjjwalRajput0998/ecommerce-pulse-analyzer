import pandas as pd
from prophet import Prophet

def get_forecast(df):
    df = df.copy()

    # rating column find karo
    rating_col = None
    for col in ['rating', 'ratings', 'review_rating', 'star_rating']:
        if col in df.columns:
            rating_col = col
            break

    if rating_col is None:
        # dummy data return karo
        dates = pd.date_range(start='2024-01-01', periods=90, freq='D')
        dummy = pd.DataFrame({'ds': dates, 'y': [10] * 90})
        rating_col = 'y'
        df_prophet = dummy
    else:
        df[rating_col] = pd.to_numeric(df[rating_col], errors='coerce')
        df = df.dropna(subset=[rating_col])
        dates = pd.date_range(start='2024-01-01', periods=len(df), freq='D')
        df_prophet = pd.DataFrame({'ds': dates, 'y': df[rating_col].values})

    model = Prophet(daily_seasonality=False, yearly_seasonality=False)
    model.fit(df_prophet)

    future = model.make_future_dataframe(periods=30)
    forecast = model.predict(future)

    return forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']]