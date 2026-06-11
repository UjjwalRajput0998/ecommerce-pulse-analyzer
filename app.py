import streamlit as st
import pandas as pd
import plotly.express as px
from sentiment import analyze_sentiment
from price_trend import get_price_trends
from forecasting import get_forecast
from report_generator import generate_report

# Page config
st.set_page_config(
    page_title="E-Commerce Pulse Analyzer",
    page_icon="📊",
    layout="wide"
)

st.title("🛒 Real-Time E-Commerce Pulse Analyzer")
st.caption("Sentiment • Price Trends • Demand Forecasting • Auto Report")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("data/reviews.csv")
    return df

df = load_data()

st.sidebar.header("Filters")
categories = df['category'].dropna().unique().tolist()
selected_category = st.sidebar.selectbox("Category Select karo", categories)

filtered_df = df[df['category'] == selected_category]

st.markdown("---")

# --- Section 1: Sentiment Analysis ---
st.subheader("💬 Review Sentiment Analysis")
sentiment_df = analyze_sentiment(filtered_df)

col1, col2, col3 = st.columns(3)
col1.metric("😊 Positive", f"{(sentiment_df['sentiment'] == 'Positive').sum()}")
col2.metric("😐 Neutral", f"{(sentiment_df['sentiment'] == 'Neutral').sum()}")
col3.metric("😠 Negative", f"{(sentiment_df['sentiment'] == 'Negative').sum()}")

fig_sentiment = px.pie(
    sentiment_df,
    names='sentiment',
    title='Sentiment Distribution',
    color_discrete_map={
        'Positive': '#2ecc71',
        'Neutral': '#f39c12',
        'Negative': '#e74c3c'
    }
)
st.plotly_chart(fig_sentiment, use_container_width=True)

st.markdown("---")

# --- Section 2: Price Trends ---
st.subheader("💰 Price Trend Analysis")
price_df = get_price_trends(filtered_df)
fig_price = px.line(
    price_df,
    x='index',
    y='discounted_price',
    title='Price Trend',
    labels={'index': 'Product Index', 'discounted_price': 'Price (₹)'}
)
st.plotly_chart(fig_price, use_container_width=True)

st.markdown("---")

# --- Section 3: Demand Forecasting ---
st.subheader("📈 Demand Forecast (Next 30 Days)")
forecast_df = get_forecast(filtered_df)
fig_forecast = px.line(
    forecast_df,
    x='ds',
    y='yhat',
    title='Predicted Demand',
    labels={'ds': 'Date', 'yhat': 'Predicted Reviews'}
)
st.plotly_chart(fig_forecast, use_container_width=True)

st.markdown("---")

# --- Section 4: Auto Report ---
st.subheader("📄 Auto Report Generate karo")
if st.button("📥 Download PDF Report"):
    path = generate_report(sentiment_df, price_df, forecast_df, selected_category)
    with open(path, "rb") as f:
        st.download_button(
            label="Click here to Download",
            data=f,
            file_name="pulse_report.pdf",
            mime="application/pdf"
        )