# ==========================================================
# Car Price Prediction using Automobile Sales Dataset
# File: train_model.py
# ==========================================================

import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

# ==========================================================
# Load Dataset
# ==========================================================

print("=" * 50)
print("Loading Dataset...")
print("=" * 50)

df = pd.read_csv("Car_Data.csv")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

print("\nDataset Loaded Successfully")
print(df.head())

print("\nDataset Shape :", df.shape)

# ==========================================================
# Remove Duplicates
# ==========================================================

df.drop_duplicates(inplace=True)

print("\nShape After Removing Duplicates :", df.shape)

# ==========================================================
# Convert Numeric Columns
# ==========================================================

numeric_columns = [
    "Sales in thousands",
    "4-year resale value",
    "Price in thousands",
    "Engine size",
    "Horsepower",
    "Wheelbase",
    "Width",
    "Length",
    "Curb weight",
    "Fuel capacity",
    "Fuel efficiency"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# ==========================================================
# Drop Date Column
# ==========================================================

if "Latest Launch" in df.columns:
    df.drop("Latest Launch", axis=1, inplace=True)

# ==========================================================
# Remove Missing Target Values
# ==========================================================

df.dropna(subset=["Price in thousands"], inplace=True)

print("\nMissing Values")
print(df.isnull().sum())

# ==========================================================
# Features and Target
# ==========================================================

X = df.drop("Price in thousands", axis=1)

y = df["Price in thousands"]

# ==========================================================
# Feature Lists
# ==========================================================

categorical_features = [
    "Manufacturer",
    "Model",
    "Vehicle type"
]

numerical_features = [
    "Sales in thousands",
    "4-year resale value",
    "Engine size",
    "Horsepower",
    "Wheelbase",
    "Width",
    "Length",
    "Curb weight",
    "Fuel capacity",
    "Fuel efficiency"
]

# ==========================================================
# Preprocessing
# ==========================================================

numeric_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="median"))
    ]
)

categorical_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        (
            "encoder",
            OneHotEncoder(
                handle_unknown="ignore"
            )
        )
    ]
)

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numerical_features),
        ("cat", categorical_transformer, categorical_features)
    ]
)

# ==========================================================
# Machine Learning Model
# ==========================================================

model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "model",
            RandomForestRegressor(
                n_estimators=200,
                random_state=42
            )
        )
    ]
)

# ==========================================================
# Split Dataset
# ==========================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\nTraining Samples :", len(X_train))
print("Testing Samples  :", len(X_test))

# ==========================================================
# Train Model
# ==========================================================

print("\nTraining Random Forest Model...")

model.fit(X_train, y_train)

print("Training Completed!")

# ==========================================================
# Prediction
# ==========================================================

predictions = model.predict(X_test)

# ==========================================================
# Evaluation
# ==========================================================

rmse = mean_squared_error(
    y_test,
    predictions
) ** 0.5

r2 = r2_score(
    y_test,
    predictions
)

print("\n" + "=" * 50)
print("MODEL PERFORMANCE")
print("=" * 50)

print(f"RMSE Score : {rmse:.2f}")
print(f"R2 Score   : {r2:.4f}")

# ==========================================================
# Save Model
# ==========================================================

with open("car_price_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("\nModel Saved Successfully!")

print("Generated File : car_price_model.pkl")

# ==========================================================
# Example Prediction
# ==========================================================

sample = X.iloc[[0]]

price = model.predict(sample)

print("\nExample Prediction")

print("--------------------------------")

print("Predicted Price :", round(price[0], 2), "thousand")

print("=" * 50)
print("Training Finished Successfully")
print("=" * 50)