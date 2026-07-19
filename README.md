# 🚗 Car Price Prediction Web Application

## 📌 Project Overview

This project is a Machine Learning based web application developed using **Python**, **Flask**, and **Scikit-learn** to predict the selling price of a car based on its specifications.

The application allows users to enter vehicle details through a web interface and predicts the estimated car price using a trained **Random Forest Regression** model.

---

# 🎯 Objective

The objective of this project is to build an end-to-end machine learning application that demonstrates:

- Data preprocessing
- Feature engineering
- Model training
- Model evaluation
- Model deployment using Flask
- User-friendly web interface

---

# 🛠 Technologies Used

- Python 3.x
- Flask
- Pandas
- NumPy
- Scikit-learn
- HTML5
- CSS3
- Bootstrap 5
- Pickle

---

# 📂 Dataset

**Dataset Name**

Car_Data.csv

The dataset contains information about different cars including:

- Manufacturer
- Model
- Vehicle Type
- Sales in Thousands
- 4-Year Resale Value
- Engine Size
- Horsepower
- Wheelbase
- Width
- Length
- Curb Weight
- Fuel Capacity
- Fuel Efficiency
- Price in Thousands (Target Variable)

---

# 📊 Data Preprocessing

The following preprocessing steps were performed:

- Removed duplicate records
- Handled missing values
- Converted numeric columns
- Removed unnecessary columns
- One-Hot Encoding for categorical features
- Feature selection
- Data splitting into training and testing sets

---

# 🤖 Machine Learning Model

Algorithm Used:

**Random Forest Regression**

Reasons for choosing Random Forest:

- High prediction accuracy
- Handles nonlinear relationships
- Less prone to overfitting
- Works well with mixed data types

---

# 📈 Model Evaluation

The model is evaluated using:

- Root Mean Squared Error (RMSE)
- R² Score (Coefficient of Determination)

Example Output:

RMSE Score : XX.XX

R² Score : 0.XX

---

# 🌐 Web Application Features

The Flask web application provides:

- User-friendly interface
- Car specification input form
- Real-time price prediction
- Responsive design
- Attractive Bootstrap UI

---

# 📁 Project Structure

```
Car-Price-Prediction/
│
├── app.py
├── train_model.py
├── predict.py
├── Car_Data.csv
├── car_price_model.pkl
├── requirements.txt
├── README.md
│
├── templates/
│   ├── index.html
│   └── result.html
│
└── static/
    └── css/
        └── style.css
```

---

# ▶️ Installation


## Step 1

Install dependencies

```bash
pip install -r requirements.txt
```

## Step 2

Train the Machine Learning model

```bash
python train_model.py
```

This creates:

```
car_price_model.pkl
```

---

## Step 3

Run Flask application

```bash
python app.py
```

---

## Step 4

Open browser

```
http://127.0.0.1:5000
```

---

# 📸 Application Workflow

1. Open the Flask application.
2. Enter the required vehicle details.
3. Click **Predict Price**.
4. View the estimated car price.

---

# 📊 Input Features

| Feature | Description |
|----------|-------------|
| Manufacturer | Car manufacturer |
| Model | Car model |
| Vehicle Type | Type of vehicle |
| Sales in Thousands | Sales value |
| 4-Year Resale Value | Resale price |
| Engine Size | Engine displacement |
| Horsepower | Engine power |
| Wheelbase | Wheelbase length |
| Width | Vehicle width |
| Length | Vehicle length |
| Curb Weight | Vehicle weight |
| Fuel Capacity | Fuel tank capacity |
| Fuel Efficiency | Mileage |

---

# 📤 Output

Predicted Car Price (in Thousands)

---

# 🚀 Future Improvements

- Add XGBoost model
- Add LightGBM model
- Hyperparameter tuning
- Interactive dashboard
- Model comparison
- Deployment on Render
- Deployment on Railway
- Deployment on Heroku
- Database integration
- User authentication

---

# 👩‍💻 Developed By

**Your Name**

Machine Learning Project

---

# 📄 License

This project is developed for educational and learning purposes.
