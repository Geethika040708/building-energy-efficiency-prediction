
import streamlit as st
import os
import pandas as pd
import joblib

# Load trained model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = joblib.load(
    os.path.join(BASE_DIR, "model_files", "energy_efficiency_model.pkl")
)

feature_names = joblib.load(
    os.path.join(BASE_DIR, "model_files", "feature_names.pkl")
)

st.set_page_config(
    page_title="Building Energy Efficiency Prediction",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 Building Energy Efficiency Prediction")

st.write(
    "Predict the heating and cooling loads of a building "
    "using its design characteristics."
)

st.subheader("Enter Building Characteristics")

# Input fields
relative_compactness = st.number_input(
    "Relative Compactness", 0.0, 1.0, 0.79
)

surface_area = st.number_input(
    "Surface Area", 0.0, value=637.0
)

wall_area = st.number_input(
    "Wall Area", 0.0, value=343.0
)

roof_area = st.number_input(
    "Roof Area", 0.0, value=147.0
)

overall_height = st.number_input(
    "Overall Height", 0.0, value=7.0
)

orientation = st.selectbox(
    "Orientation", [2, 3, 4, 5]
)

glazing_area = st.number_input(
    "Glazing Area", 0.0, 1.0, 0.0
)

glazing_area_distribution = st.selectbox(
    "Glazing Area Distribution", [0, 1, 2, 3, 4, 5]
)

if st.button("Predict Energy Loads"):

    input_data = pd.DataFrame([[
        relative_compactness,
        surface_area,
        wall_area,
        roof_area,
        overall_height,
        orientation,
        glazing_area,
        glazing_area_distribution
    ]], columns=feature_names)

    predictions = model.predict(input_data)

    st.subheader("Prediction Results")

    st.success(
        f"Predicted Heating Load: {predictions[0][0]:.2f}"
    )

    st.success(
        f"Predicted Cooling Load: {predictions[0][1]:.2f}"
    )
