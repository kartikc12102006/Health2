pip install streamlit
import streamlit as st
import joblib
import numpy as np

model = joblib.load("model.pkl")

st.title("🏥 Healthcare Risk Prediction App")
st.write("Predict heart disease risk using AI")

age = st.number_input("Age", 1, 100)
bp = st.number_input("Resting Blood Pressure")
chol = st.number_input("Cholesterol")
hr = st.number_input("Max Heart Rate")
sex = st.selectbox("Sex", [0, 1])  # 1=Male
exercise = st.selectbox("Exercise Induced Angina", [0, 1])

if st.button("Predict Risk"):
    input_data = np.array([[age, sex, bp, chol, hr, exercise]])
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠️ High Risk Detected")
    else:
        st.success("✅ Low Risk")
