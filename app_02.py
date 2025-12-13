import streamlit as st
import pandas as pd

st.title("Biomedical Clinical Dashboard")
st.write("## Patient Vitals Monitor")

# 1. Patient Name (Defaulting to Mr. X)
patient_name = st.text_input("Enter Patient Name", "Janab e Ali")

# 2. Age Input
age = st.number_input("Patient Age", min_value=0, max_value=120, value=45)

# 3. Diagnosis Dropdown
diagnosis = st.selectbox("Primary Diagnosis", [
    "Healthy",
    "Hypertension",
    "Type 2 Diabetes", 
    "Migraine",
    "Viral Infection"
])

st.write(f"Analyzing Record for: **{patient_name}** ({age} years old)")
st.divider()

heart_rate = st.slider("Heart Rate (BPM)", 40, 200, 72)

if heart_rate > 100:
    st.error(f"High Alert: {patient_name} has Tachycardia!")
else:
    st.success(f"{patient_name} is stable.")