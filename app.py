from flask import Flask, render_template, request
from predict import predict_price

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:
        manufacturer = request.form.get("manufacturer")
        model_name = request.form.get("model")
        vehicle_type = request.form.get("vehicle_type")

        sales = float(request.form.get("sales"))
        resale = float(request.form.get("resale"))
        engine = float(request.form.get("engine"))
        horsepower = float(request.form.get("horsepower"))
        wheelbase = float(request.form.get("wheelbase"))
        width = float(request.form.get("width"))
        length = float(request.form.get("length"))
        curb_weight = float(request.form.get("curb_weight"))
        fuel_capacity = float(request.form.get("fuel_capacity"))
        fuel_efficiency = float(request.form.get("fuel_efficiency"))

        prediction = predict_price(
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
        )

        return render_template(
            "result.html",
            prediction=prediction
        )

    except Exception as e:

        return render_template(
            "result.html",
            prediction=f"Error : {str(e)}"
        )


if __name__ == "__main__":
    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )