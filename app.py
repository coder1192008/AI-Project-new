from flask import Flask, render_template, request

app = Flask(__name__)

# Replace this with your actual AQI + ML calculation logic
def calculate_aqi(inputs):
    dominant_pollutant = max(inputs, key=inputs.get)
    final_aqi_interpolation = max(inputs.values()) * 20  # Example scaling
    final_category = "Moderate" if final_aqi_interpolation < 200 else "Unhealthy"
    health_message = "Breathing discomfort to heart patients."
    improvement_tip = "Ensure good ventilation and avoid enclosed vehicle idling."
    interpolation_results = {
        k: {"AQI": v*20, "Category": "Moderate" if v*20 < 200 else "Unhealthy"} 
        for k, v in inputs.items()
    }
    ml_predicted_aqi = sum(inputs.values()) * 13.662  # Dummy ML prediction
    return {
        "dominant_pollutant": dominant_pollutant,
        "final_aqi_interpolation": final_aqi_interpolation,
        "final_category": final_category,
        "health_message": health_message,
        "improvement_tip": improvement_tip,
        "inputs": inputs,
        "interpolation_results": interpolation_results,
        "ml_predicted_aqi": round(ml_predicted_aqi, 2)
    }

@app.route("/", methods=["GET", "POST"])
def index():
    data = None  # initialize as None
    if request.method == "POST":
        try:
            inputs = {
                "CO": float(request.form.get("CO", 0)),
                "NO2": float(request.form.get("NO2", 0)),
                "O3": float(request.form.get("O3", 0)),
                "PM10": float(request.form.get("PM10", 0)),
                "PM2.5": float(request.form.get("PM2.5", 0)),
                "SO2": float(request.form.get("SO2", 0)),
            }
            data = calculate_aqi(inputs)
        except ValueError:
            data = {"error": "Invalid input! Please enter numbers only."}

    return render_template("index.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)
