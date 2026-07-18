import streamlit as st
import pickle
import pandas as pd

# Load model

with open("crop_model.pkl", "rb") as file:
    model = pickle.load(file)

# Page title

st.title("🌱 OptiCrop - Smart Crop Recommendation System")

st.write("Enter soil and climate parameters to predict the best crop.")

# User inputs

N = st.number_input("Nitrogen (N)", min_value=0)
P = st.number_input("Phosphorus (P)", min_value=0)
K = st.number_input("Potassium (K)", min_value=0)

temperature = st.number_input("Temperature")
humidity = st.number_input("Humidity")

ph = st.number_input("Soil pH")
rainfall = st.number_input("Rainfall")

# Prediction button

if st.button("Predict Crop"):

    input_data = pd.DataFrame(
        [[N, P, K, temperature, humidity, ph, rainfall]],
        columns=[
            "N",
            "P",
            "K",
            "temperature",
            "humidity",
            "ph",
            "rainfall"
        ]
    )

    prediction = model.predict(input_data)

    st.success(f"Recommended Crop: {prediction[0]}")
import pickle
import pandas as pd

# Load model

with open("crop_model.pkl", "rb") as file:
    model = pickle.load(file)

# Page title

st.title("🌱 OptiCrop - Smart Crop Recommendation System")

st.write("Enter soil and climate parameters to predict the best crop.")

# User inputs

N = st.number_input("Nitrogen (N)", min_value=0)
P = st.number_input("Phosphorus (P)", min_value=0)
K = st.number_input("Potassium (K)", min_value=0)

temperature = st.number_input("Temperature")
humidity = st.number_input("Humidity")

ph = st.number_input("Soil pH")
rainfall = st.number_input("Rainfall")

# Prediction button

if st.button("Predict Crop"):

    input_data = pd.DataFrame(
        [[N, P, K, temperature, humidity, ph, rainfall]],
        columns=[
            "N",
            "P",
            "K",
            "temperature",
            "humidity",
            "ph",
            "rainfall"
        ]
    )

    prediction = model.predict(input_data)

    st.success(f"Recommended Crop: {prediction[0]}")
import pickle
import pandas as pd

# Load model

with open("crop_model.pkl", "rb") as file:
    model = pickle.load(file)

# Page title

st.title("🌱 OptiCrop - Smart Crop Recommendation System")

st.write("Enter soil and climate parameters to predict the best crop.")

# User inputs

N = st.number_input("Nitrogen (N)", min_value=0)
P = st.number_input("Phosphorus (P)", min_value=0)
K = st.number_input("Potassium (K)", min_value=0)

temperature = st.number_input("Temperature")
humidity = st.number_input("Humidity")

ph = st.number_input("Soil pH")
rainfall = st.number_input("Rainfall")

# Prediction button

if st.button("Predict Crop"):

    input_data = pd.DataFrame(
        [[N, P, K, temperature, humidity, ph, rainfall]],
        columns=[
            "N",
            "P",
            "K",
            "temperature",
            "humidity",
            "ph",
            "rainfall"
        ]
    )

    prediction = model.predict(input_data)

    st.success(f"Recommended Crop: {prediction[0]}")