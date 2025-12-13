import streamlit as st
import pandas as pd

st.title("BioMedical Clinical Dashboard")
st.write("## Patient Vitals Monitor")

# Create a mock patient
patient_name = st.text_input("Enter Patient Name", "Abdullah")
heart_rate = st.slider("Heart Rate (BPM)", 44, 222, 72)

if heart_rate > 100:
    st.error(f"High Alert: {patient_name} has Tachycardia!")
else:
    st.success(f"{patient_name} is stable.")