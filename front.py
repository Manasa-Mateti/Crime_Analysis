import streamlit as st
import requests

st.title("Forensic Crime Prediction System")

st.write("Enter forensic evidence details.")

weapon = st.selectbox("Weapon Used", ["Knife", "Gun", "None"])
location = st.selectbox(" Crime Location", ["Street", "Home", "Office", "Bank"])
time = st.selectbox("Time of crime", ["Day", "Night"])
fingerprint = st.selectbox("Fingerprint Match", ["Yes", "No"])

weapon_map = {"Knife": 0, "Gun": 1, "None": 2}
location_map = {"Street": 0, "Home": 1, "Office": 2, "Bank": 3}
time_map = {"Day": 0, "Night": 1}
fingerprint_map = {"Yes": 1, "No": 0}

if st.button("Predict Crime Type"):
    data = {
        "weapon": weapon_map[weapon],
        "location": location_map[location],
        "time": time_map[time],
        "fingerprint": fingerprint_map[fingerprint]
    }

    try:
        response = requests.post("http://localhost:8000/predict", json=data)

        if response.status_code == 200:
            result = response.json()
            st.success(f"Predicted Crime Type: {result['predicted_crime_type']}")
        else:
            st.error("API Error")

    except:
        st.error("❌ Backend not running")