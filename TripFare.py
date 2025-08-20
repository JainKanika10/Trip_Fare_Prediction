import streamlit as st
import pandas as pd
import pickle
from datetime import datetime, time

# -----------------------------
# Load trained model & features
# -----------------------------
with open("best_model_with_features.pkl", "rb") as file:
    model_data = pickle.load(file)

model = model_data['model']
feature_names = model_data['feature_names']   # exact order from training

st.title("Dynamic Trip Fare Prediction 🚖")

# -----------------------------
# Example trips
# -----------------------------
example_trips = {
    "Example 1 - Short Day Trip": {
        "pickup_latitude": 40.7769,
        "pickup_longitude": -73.9813,
        "dropoff_latitude": 40.7128,
        "dropoff_longitude": -73.9855,
        "trip_distance": 2.5,
        "passenger_count": 1,
        "extra": 0.5,
        "pickup_hour": 10
    },
    "Example 2 - Night Trip": {
        "pickup_latitude": 40.7580,
        "pickup_longitude": -73.9855,
        "dropoff_latitude": 40.7306,
        "dropoff_longitude": -73.9352,
        "trip_distance": 5.0,
        "passenger_count": 2,
        "extra": 1.0,
        "pickup_hour": 3
    },
    "Example 3 - Long Afternoon Trip": {
        "pickup_latitude": 40.6413,
        "pickup_longitude": -73.7781,
        "dropoff_latitude": 40.7769,
        "dropoff_longitude": -73.9813,
        "trip_distance": 12.0,
        "passenger_count": 3,
        "extra": 2.0,
        "pickup_hour": 15
    }
}

selected_example = st.selectbox("Select an example trip (optional)", ["None"] + list(example_trips.keys()))

# -----------------------------
# Collect user input dynamically
# -----------------------------
input_data = {}
for feature in feature_names:
    if selected_example != "None" and feature in example_trips[selected_example]:
        default_value = example_trips[selected_example][feature]
    else:
        default_value = 0

    if feature == "pickup_hour":
        input_data[feature] = st.slider("Pickup Hour", 0, 23, int(default_value))
    elif feature == "passenger_count":
        input_data[feature] = st.slider("Passenger Count", 1, 6, int(default_value) if default_value else 1)
    elif feature in ["is_night", "am_pm"]:
        input_data[feature] = st.selectbox(f"{feature.replace('_',' ').title()}", [0, 1], index=int(default_value) if default_value in [0,1] else 0)
    else:
        input_data[feature] = st.number_input(f"{feature.replace('_',' ').title()}", value=float(default_value))

# -----------------------------
# Special handling for time-based features
# -----------------------------
pickup_date = st.date_input("Pickup Date", value=datetime.today())
pickup_time = st.time_input("Pickup Time", value=time(input_data.get('pickup_hour', 12), 0))



# -----------------------------
# Convert to DataFrame with correct order
# -----------------------------
input_features = pd.DataFrame([input_data])
input_features = input_features.reindex(columns=feature_names, fill_value=0)

# Show summary
st.write("### Trip Details Entered")
st.write(input_features)

# -----------------------------
# Prediction
# -----------------------------
if st.button("Predict Fare"):
    fare = model.predict(input_features)[0]
    st.success(f"Estimated Fare: ${fare:.2f}")
