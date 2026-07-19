import pickle
import pandas as pd

# Load trained pipeline model
model = pickle.load(open("car_price_model.pkl", "rb"))

def predict_price(
    manufacturer,
    model_name,
    vehicle_type,
    sales,
    resale,
    engine,
    horsepower,
    wheelbase,
    width,
    length,
    curb_weight,
    fuel_capacity,
    fuel_efficiency
):

    data = pd.DataFrame([{
        "Manufacturer": manufacturer,
        "Model": model_name,
        "Sales in thousands": sales,
        "4-year resale value": resale,
        "Vehicle type": vehicle_type,
        "Engine size": engine,
        "Horsepower": horsepower,
        "Wheelbase": wheelbase,
        "Width": width,
        "Length": length,
        "Curb weight": curb_weight,
        "Fuel capacity": fuel_capacity,
        "Fuel efficiency": fuel_efficiency
    }])

    prediction = model.predict(data)

    return round(float(prediction[0]), 2)