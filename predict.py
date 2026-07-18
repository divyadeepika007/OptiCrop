import pickle
import pandas as pd

# Load trained model

with open("crop_model.pkl", "rb") as file:
    model = pickle.load(file)

print("Crop Prediction System")

# User inputs

N = float(input("Enter Nitrogen value: "))
P = float(input("Enter Phosphorus value: "))
K = float(input("Enter Potassium value: "))
temperature = float(input("Enter Temperature value: "))
humidity = float(input("Enter Humidity value: "))
ph = float(input("Enter Soil pH value: "))
rainfall = float(input("Enter Rainfall value: "))

# Create input array

input_data = pd.DataFrame(
    [[N, P, K, temperature, humidity, ph, rainfall]],
    columns=["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
)

# Prediction

prediction = model.predict(input_data)

print("\nRecommended Crop:")
print(prediction[0])