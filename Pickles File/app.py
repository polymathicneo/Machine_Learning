import streamlit as st
import pandas as pd
import joblib


model = joblib.load("Logistic_Reg_heart.pkl")
scaler = joblib.load("scaler.pkl")
expected_columns = joblib.load("columns.pkl")

st.title("Heart Prediction by Neo Sedai")
st.markdown("Provide the following Details")
age = st.slider("Age", 18, 100, 40)
sex = st.selectbox("SEX"['M', 'F'])
chest_pain = st.selectbox("Chest Pain Type", ["ATA", "NAP", "TA", "ASY"])