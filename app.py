import streamlit as st
import joblib
import numpy as np

model = joblib.load("model.pkl")

st.title("🏥 Healthcare Risk Prediction")

age = st.number_input("Age", 1, 100)
sex = st.selectbox("Sex (1=Male, 0=Female)", [0, 1])
cp = st.number_input("Chest Pain Type (0–3)")
trestbps = st.number_input("Resting Blood Pressure")
chol = st.number_input("Cholesterol")
fbs = st.selectbox("Fasting Blood Sugar > 120", [0, 1])
restecg = st.number_input("ECG Result (0–2)")
thalach = st.number_input("Max Heart Rate")
exang = st.selectbox("Exercise Induced Angina", [0, 1])
oldpeak = st.number_input("ST Depression")
slope = st.number_input("Slope (0–2)")
ca = st.number_input("Major Vessels (0–3)")
thal = st.number_input("Thal (1–3)")

if st.button("Predict"):
    input_data = np.array([[
        age, sex, cp, trestbps, chol, fbs,
        restecg, thalach, exang, oldpeak,
        slope, ca, thal
    ]])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠️ High Risk of Heart Disease")
    else:
        st.success("✅ Low Risk")

st.warning("This app is for educational purposes only.")
