import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt

st.title("🐍 Simple Snake Bite Helper")

# ----------------------------
# Colorblind-safe palette (Okabe–Ito)
# ----------------------------
COLORBLIND_COLORS = [
    "#0072B2",  # Blue
    "#E69F00",  # Orange
    "#009E73",  # Green
    "#CC79A7",  # Purple
    "#F0E442",  # Yellow
    "#56B4E9",  # Light blue
    "#D55E00"   # Red-orange
]

# ----------------------------
# Snake database
# ----------------------------
snake_info = {
    "Cobra": {
        "Venom": "Neurotoxic",
        "First Aid": "Keep patient calm, immobilize limb, apply pressure bandage, go to hospital.",
        "Antivenom": "Polyvalent Anti-Snake Venom (ASV)"
    },
    "Viper": {
        "Venom": "Hemotoxic",
        "First Aid": "Keep limb still, NO pressure bandage, remove rings/watches, go to hospital.",
        "Antivenom": "Viper-specific ASV"
    },
    "Krait": {
        "Venom": "Neurotoxic (Severe)",
        "First Aid": "Monitor breathing, immobilize limb, urgent hospital care.",
        "Antivenom": "Polyvalent ASV (high dose)"
    },
    "Non-venomous": {
        "Venom": "None",
        "First Aid": "Wash wound with soap + water, apply antiseptic.",
        "Antivenom": "Not required"
    }
}

blood_groups = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
FILE = "snakebite_records.csv"

# ----------------------------
# Ensure CSV exists with headers
# ----------------------------
if not os.path.exists(FILE):
    pd.DataFrame(
        columns=["Name", "Age", "Blood Group", "Snake", "First Aid", "Antivenom"]
    ).to_csv(FILE, index=False)

# ----------------------------
# Data Entry Form
# ----------------------------
st.subheader("New Snake Bite Case")

with st.form("snake_form"):
    name = st.text_input("Patient Name")
    age = st.number_input("Age", min_value=0, max_value=120)
    blood_group = st.selectbox("Blood Group", blood_groups)
    snake = st.selectbox("Suspected Snake", list(snake_info.keys()))
    submitted = st.form_submit_button("Save Case")

# ----------------------------
# Save to CSV safely
# ----------------------------
if submitted:
    data = snake_info[snake]

    df_new = pd.DataFrame([{
        "Name": name,
        "Age": age,
        "Blood Group": blood_group,
        "Snake": snake,
        "First Aid": data["First Aid"],
        "Antivenom": data["Antivenom"]
    }])

    write_header = not os.path.exists(FILE) or os.stat(FILE).st_size == 0
    df_new.to_csv(FILE, mode="a", header=write_header, index=False)

    st.success("Case saved!")

    st.write("### First Aid Advice")
    st.info(data["First Aid"])

    st.write("### Suggested Antivenom")
    st.warning(data["Antivenom"])

st.divider()

# ----------------------------
# Load Records + Analytics
# ----------------------------
st.subheader("Previous Records & Analysis")

if st.button("Load Saved Cases"):
    df = pd.read_csv(FILE)
    st.dataframe(df)

    # ----------------------------
    # Analytics Section
    # ----------------------------
    st.subheader("📊 Snake Bite Analysis")

    # ---- Age-wise chart ----
    bins = [0, 10, 20, 30, 40, 50, 60, 120]
    labels = ["0-10", "11-20", "21-30", "31-40", "41-50", "51-60", "60+"]

    df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
    df["Age Group"] = pd.cut(df["Age"], bins=bins, labels=labels)

    age_counts = df["Age Group"].value_counts().sort_index()

    st.write("### Age-wise Snake Bite Cases")
    fig, ax = plt.subplots()
    ax.bar(
        age_counts.index.astype(str),
        age_counts.values,
        color=COLORBLIND_COLORS[:len(age_counts)]
    )
    ax.set_xlabel("Age Group")
    ax.set_ylabel("Number of Cases")
    ax.set_title("Age-wise Snake Bite Distribution")
    st.pyplot(fig)

    # ---- Snake-wise chart ----
    snake_counts = df["Snake"].value_counts()

    st.write("### Snake-wise Snake Bite Cases")
    fig, ax = plt.subplots()
    ax.bar(
        snake_counts.index,
        snake_counts.values,
        color=COLORBLIND_COLORS[:len(snake_counts)]
    )
    ax.set_xlabel("Snake Type")
    ax.set_ylabel("Number of Cases")
    ax.set_title("Snake-wise Distribution")
    st.pyplot(fig)

    # ---- Blood-group-wise chart ----
    blood_counts = df["Blood Group"].value_counts()

    st.write("### Blood Group-wise Snake Bite Cases")
    fig, ax = plt.subplots()
    ax.bar(
        blood_counts.index,
        blood_counts.values,
        color=COLORBLIND_COLORS[:len(blood_counts)]
    )
    ax.set_xlabel("Blood Group")
    ax.set_ylabel("Number of Cases")
    ax.set_title("Blood Group-wise Distribution")
    st.pyplot(fig)
