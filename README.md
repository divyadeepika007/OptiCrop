# 🌱 OptiCrop - Smart Agricultural Production Optimization Engine

## 📌 Project Overview

OptiCrop is a Machine Learning-based crop recommendation system that suggests the most suitable crop based on soil nutrients and environmental conditions.

The system uses soil parameters like Nitrogen (N), Phosphorus (P), Potassium (K), pH value, and climate conditions like temperature, humidity, and rainfall to recommend the best crop.

## 🚀 Features

- Dataset analysis and visualization
- Soil parameter-based crop prediction
- Machine Learning model using Random Forest Algorithm
- High accuracy crop recommendation
- User-friendly Streamlit web interface

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit

## 🤖 Machine Learning Model

Algorithm Used:
- Random Forest Classifier

Model Accuracy:
- 99.31%

## 📂 Project Structure

OptiCrop/
│
├── app.py
├── predict.py
├── app_streamlit.py
├── crop_model.pkl
├── requirements.txt
│
└── dataset/
    └── Crop_recommendation.csv

## ▶️ How to Run

Install required libraries:

```bash
pip install -r requirements.txt
```

Run Streamlit application:

```bash
streamlit run app_streamlit.py
```

## 🌾 Output

The system predicts the most suitable crop based on user-provided soil and climate parameters.
The application provides crop recommendations through an interactive Streamlit web interface.