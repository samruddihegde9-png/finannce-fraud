import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from src.predict import predict_transaction
from src.utils import fraud_reason

from faker import Faker
import random
import time

fake = Faker()

st.set_page_config(page_title="AI Fraud Detection", layout="wide")

st.title("💳 AI Personal Finance Fraud Detection")
st.write("Enter transaction details to check if it is fraudulent.")

# -----------------------------
# Transaction Input Section
# -----------------------------

col1, col2 = st.columns(2)

with col1:
    amount = st.number_input(
        "Transaction Amount ($)",
        min_value=0.0,
        max_value=100000.0,
        value=100.0,
        step=10.0
    )

    time_input = st.slider("Transaction Hour", 0, 23)

with col2:
    location_score = st.slider("Location Risk Score", 0.0, 1.0)
    merchant_score = st.slider("Merchant Risk Score", 0.0, 1.0)

if st.button("Check Transaction"):

    prediction, probability = predict_transaction(
        amount,
        time_input,
        location_score,
        merchant_score
    )

    risk = probability * 100

    if prediction == 1:
        st.error(f"⚠ Fraud Detected! Probability: {risk:.2f}%")
    else:
        st.success(f"✅ Transaction Safe. Fraud Probability: {risk:.2f}%")

    # -----------------------------
    # Risk Level Indicator
    # -----------------------------

    if risk < 30:
        st.info("🟢 Low Risk Transaction")
    elif risk < 70:
        st.warning("🟡 Medium Risk Transaction")
    else:
        st.error("🔴 High Risk Transaction")

    # -----------------------------
    # AI Explanation
    # -----------------------------

    st.subheader("AI Explanation")

    reasons = fraud_reason(
        amount,
        time_input,
        location_score,
        merchant_score
    )

    for r in reasons:
        st.write("•", r)

    # -----------------------------
    # Fraud Risk Gauge
    # -----------------------------

    st.subheader("Fraud Risk Meter")

    gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=risk,
        title={'text': "Fraud Risk (%)"},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "red"},
            'steps': [
                {'range': [0, 30], 'color': "green"},
                {'range': [30, 70], 'color': "yellow"},
                {'range': [70, 100], 'color': "red"},
            ],
        }
    ))

    st.plotly_chart(gauge, use_container_width=True)

st.divider()

# -----------------------------
# Transaction Insights Section
# -----------------------------

st.header("📊 Transaction Insights")

uploaded_file = st.file_uploader("Upload transaction CSV", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.subheader("Fraud Statistics")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Transactions", len(df))

    if "Class" in df.columns:
        fraud_count = df["Class"].sum()
        fraud_rate = (fraud_count / len(df)) * 100

        col2.metric("Fraud Transactions", fraud_count)
        col3.metric("Fraud Rate", f"{fraud_rate:.2f}%")

    st.divider()

    if "Class" in df.columns:
        st.subheader("Fraud vs Safe Transactions")

        pie = px.pie(
            df,
            names="Class",
            title="Fraud Distribution",
            color="Class",
            color_discrete_map={0: "green", 1: "red"}
        )

        st.plotly_chart(pie)

    if "Amount" in df.columns:
        st.subheader("Transaction Amount Distribution")

        fig = px.histogram(
            df,
            x="Amount",
            nbins=50,
            title="Transaction Amount Distribution"
        )

        st.plotly_chart(fig)

st.divider()

# -----------------------------
# Live Fraud Detection Simulation
# -----------------------------

st.header("🔴 Live Fraud Detection Simulation")

if st.button("Start Live Monitoring"):

    placeholder = st.empty()

    for i in range(10):

        amount_live = random.uniform(10, 5000)
        hour_live = random.randint(0, 23)
        location_live = random.uniform(0, 1)
        merchant_live = random.uniform(0, 1)

        prediction, probability = predict_transaction(
            amount_live,
            hour_live,
            location_live,
            merchant_live
        )

        data = {
            "Amount": round(amount_live, 2),
            "Hour": hour_live,
            "Location Risk": round(location_live, 2),
            "Merchant Risk": round(merchant_live, 2),
            "Fraud Probability": f"{probability*100:.2f}%"
        }

        df_live = pd.DataFrame([data])

        with placeholder.container():

            st.subheader("Incoming Transaction")
            st.dataframe(df_live)

            if prediction == 1:
                st.error("⚠ Fraudulent Transaction Detected!")
            else:
                st.success("✅ Transaction Approved")

        time.sleep(2)