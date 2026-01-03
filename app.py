import streamlit as st
import pandas as pd
import numpy as np
import pickle
from sklearn.preprocessing import StandardScaler

if "page" not in st.session_state:
    st.session_state.page = "form"

if "result" not in st.session_state:
    st.session_state.result = None

# Load trained model
with open("./notebooks/rf_model.pkl", "rb") as f:
    model = pickle.load(f)

# Load trained scaler
with open("./notebooks/scaler.pkl", "rb") as f:
    scaler = pickle.load(f)
       # or load pickle if saved


# ---------- PAGE CONFIG ----------
    st.set_page_config(page_title="Student Performance Predictor", layout="centered")

    # ---------- CUSTOM CSS ----------
    st.markdown("""
    <style>
    /* Background gradient */
    .stApp {
        background: linear-gradient(135deg, #fff4b0, #ffc0e6);
    }

    /* Title */
    .title-text {
        font-family: 'Impact', sans-serif;
        text-align: center;
        font-size: 48px;
        margin-bottom: 30px;
    }

    /* Labels */
    .label {
        font-family: 'Georgia', serif;
        font-size: 22px;
        font-weight: bold;
    }

    /* Input boxes */
    input {
        background-color: #ffc9e8 !important;
        border-radius: 10px !important;
        border: 2px solid #fff1a8 !important;
        font-size: 18px !important;
    }

    /* Predict button */
    div.stButton > button {
        width: 100%;
        height: 60px;
        font-size: 26px;
        font-weight: bold;
        border-radius: 30px;
        background-color: #fff1a8;
        color: black;
        border: 3px solid #d67bff;
    }

    /* Result text */
    .result-title {
        text-align: center;
        font-family: 'Impact', sans-serif;
        font-size: 44px;
        margin-top: 60px;
    }

    .result-value {
        text-align: center;
        font-size: 36px;
        font-style: italic;
    }
    </style>
    """, unsafe_allow_html=True)
if st.session_state.page == "form":
    # ---------- TITLE ----------
    st.markdown('<div class="title-text">STUDENT PERFORMANCE<br>PREDICTOR</div>', unsafe_allow_html=True)

    # ---------- INPUT FORM ----------
    with st.form("student_form"):
        col1, col2 = st.columns(2)

        with col1:
            st.markdown('<div class="label">Study Hours</div>', unsafe_allow_html=True)
            study_hours = st.number_input("", min_value=0.0, max_value=10.0, value=5.0)

            st.markdown('<div class="label">Attendance (%)</div>', unsafe_allow_html=True)
            Attendance = st.number_input(" ", min_value=0.0, max_value=100.0, value=50.0)

        with col2:
            st.markdown('<div class="label">Socioeconomic Score</div>', unsafe_allow_html=True)
            Socioeconomic_Score = st.number_input("  ", min_value=0.0, max_value=1.0, value=0.5)

            st.markdown('<div class="label">Sleep Hours</div>', unsafe_allow_html=True)
            Sleep_Hours = st.number_input("   ", min_value=0.0, max_value=10.0, value=5.0)

        submitted = st.form_submit_button("Predict")

    # ---------- PREDICTION PLACEHOLDER ----------
    if submitted:
        # Create DataFrame (same format you used earlier)
        input_data = pd.DataFrame(
            [[Socioeconomic_Score, study_hours, Sleep_Hours, Attendance]],
            columns=['Socioeconomic Score', 'Study Hours', 'Sleep Hours', 'Attendance (%)']
        )
        input_scaled = scaler.transform(input_data)
        prediction = model.predict(input_scaled)[0]

        st.session_state.result = prediction
        st.session_state.page = "result"
        st.rerun()
if st.session_state.page == "result":
    left, center, right = st.columns([1, 2, 1])

    with center:
        st.markdown(
            '<div class="result-title">Your Performance<br>is</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f'<div class="result-value">{st.session_state.result:.2f}</div>',
            unsafe_allow_html=True
        )

        st.markdown("<br>", unsafe_allow_html=True)

        if st.button("🔙 Go Back"):
            st.session_state.page = "form"
            st.rerun()





