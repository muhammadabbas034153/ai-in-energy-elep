import streamlit as st
import pandas as pd

st.set_page_config(page_title="⚡ AI in Energy", layout="wide")

st.title("⚡ Welcome to AI in Energy Dashboard")

uploaded_file = st.file_uploader("Upload your electricity CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("📊 Your Data:")
    st.dataframe(df.head())

    # Show Max Demand
    max_demand = df['load_kw'].max()
    st.metric("Max Demand", f"{max_demand} kW")

    # Simple Chart
    st.line_chart(df.set_index('timestamp')['load_kw'])

    # Fake Anomaly Alert
    st.warning("🚨 Suspicious Activity Detected! Load dropped to 0 during peak hours.")

st.sidebar.title("Navigation")
st.sidebar.info("Upload data → View KPIs → See Forecasts → Catch Thieves!")