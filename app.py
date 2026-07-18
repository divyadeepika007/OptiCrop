import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read the dataset
df = pd.read_csv("dataset/Crop_recommendation.csv")

# Display first 5 rows
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDescriptive Statistics:")
print(df.describe())

# Set plot style
plt.style.use("fivethirtyeight")

# Distribution plot for Nitrogen
plt.figure(figsize=(8,5))
sns.histplot(df["N"], kde=True)
plt.title("Distribution of Nitrogen (N)")
plt.xlabel("Nitrogen")
plt.ylabel("Frequency")
plt.show()

# Distribution plot for Phosphorous
plt.figure(figsize=(8,5))
sns.histplot(df["P"], kde=True)
plt.title("Distribution of Phosphorous (P)")
plt.xlabel("Phosphorous")
plt.ylabel("Frequency")
plt.show()

# Distribution plot for Potassium
plt.figure(figsize=(8,5))
sns.histplot(df["K"], kde=True)
plt.title("Distribution of Potassium (K)")
plt.xlabel("Potassium")
plt.ylabel("Frequency")
plt.show()

# Distribution plot for Temperature
plt.figure(figsize=(8,5))
sns.histplot(df["temperature"], kde=True)
plt.title("Distribution of Temperature")
plt.xlabel("Temperature")
plt.ylabel("Frequency")
plt.show()

print("All graphs completed!")

# Distribution plot for Humidity
plt.figure(figsize=(8,5))
sns.histplot(df["humidity"], kde=True)
plt.title("Distribution of Humidity")
plt.xlabel("Humidity")
plt.ylabel("Frequency")
plt.show()

# Distribution plot for pH
plt.figure(figsize=(8,5))
sns.histplot(df["ph"], kde=True)
plt.title("Distribution of pH")
plt.xlabel("pH")
plt.ylabel("Frequency")
plt.show()

# Distribution plot for Rainfall
plt.figure(figsize=(8,5))
sns.histplot(df["rainfall"], kde=True)
plt.title("Distribution of Rainfall")
plt.xlabel("Rainfall")
plt.ylabel("Frequency")
plt.show()

# Bivariate Analysis - Humidity vs Temperature

plt.figure(figsize=(12,6))
sns.scatterplot(data=df, x="humidity", y="temperature", hue="label")

plt.title("Humidity vs Temperature by Crop")
plt.xlabel("Humidity")
plt.ylabel("Temperature")

plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
plt.show()

# Multivariate Analysis - Correlation Heatmap

plt.figure(figsize=(8,6))

sns.heatmap(
    df.select_dtypes(include=["number"]).corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")
plt.show()

# Outlier Detection - Boxplot for Potassium

plt.figure(figsize=(8,5))
sns.boxplot(y=df["K"])

plt.title("Box Plot for Potassium (K)")
plt.ylabel("Potassium")
plt.show()

# Boxplot for Nitrogen
plt.figure(figsize=(8,5))
sns.boxplot(y=df["N"])
plt.title("Box Plot for Nitrogen (N)")
plt.ylabel("Nitrogen")
plt.show()


# Boxplot for Phosphorous
plt.figure(figsize=(8,5))
sns.boxplot(y=df["P"])
plt.title("Box Plot for Phosphorous (P)")
plt.ylabel("Phosphorous")
plt.show()


# Boxplot for Rainfall
plt.figure(figsize=(8,5))
sns.boxplot(y=df["rainfall"])
plt.title("Box Plot for Rainfall")
plt.ylabel("Rainfall")
plt.show()

print("Outlier Detection Completed!")

# Correlation Analysis

plt.figure(figsize=(10,6))

correlation = df.corr(numeric_only=True)

sns.heatmap(correlation, annot=True, cmap="coolwarm")

plt.title("Correlation Heatmap")

plt.show()

print("Correlation Analysis Completed!")

# Crop Label Count Analysis

plt.figure(figsize=(12,6))

crop_count = df["label"].value_counts()

sns.barplot(x=crop_count.index, y=crop_count.values)

plt.xticks(rotation=90)

plt.title("Number of Samples for Each Crop")

plt.xlabel("Crop")

plt.ylabel("Count")

plt.show()

print("\nCrop Distribution:")
print(crop_count)

print("Crop Label Analysis Completed!")

# Separate Features and Target

X = df.drop("label", axis=1)
y = df["label"]

print("\nFeatures (X):")
print(X.head())

print("\nTarget (y):")
print(y.head())

print("\nFeature Shape:")
print(X.shape)

print("\nTarget Shape:")
print(y.shape)

print("Features and Target Separation Completed!")

# Train-Test Split

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Data Shape:")
print(X_train.shape)

print("\nTesting Data Shape:")
print(X_test.shape)

print("Train-Test Split Completed!")

# Model Training

from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

print("Model Training Completed!")

# Model Evaluation

from sklearn.metrics import accuracy_score, classification_report

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:")
print(accuracy)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))
# Save the trained model

import pickle

with open("crop_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model Saved Successfully!")