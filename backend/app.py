

from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable Cross-Origin requests

# ===== Load model =====
MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models", "solar_yield_model.pkl")
model = joblib.load(MODEL_PATH)

@app.route('/')
def home():
    return jsonify({"message": "☀️ Solar Yield Prediction API is running!"})

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        # Parse DATE_TIME if provided by the frontend
        if "DATE_TIME" in data:
            # The frontend sends a string like "15-05-2020 12:00", so we parse it with strptime
            dt = datetime.strptime(data["DATE_TIME"], "%d-%m-%Y %H:%M")
            data["year"] = dt.year

            if data["year"] < 2020:
                return jsonify({"error": "Past years before 2020 are not allowed", "status": "failed"}), 400

            data["month"] = dt.month
            data["day"] = dt.day
            data["hour"] = dt.hour
            data["weekday"] = dt.weekday()

        features = [
            "DC_POWER", "AC_POWER", "AMBIENT_TEMPERATURE",
            "MODULE_TEMPERATURE", "IRRADIATION",
            "year", "month", "day", "hour", "weekday"
        ]

        input_df = pd.DataFrame([data], columns=features)
        prediction = model.predict(input_df)[0]

        return jsonify({
            "predicted_yield": round(float(prediction), 2),
            "status": "success"
        })
    except Exception as e:
        return jsonify({"error": str(e), "status": "failed"})

if __name__ == "__main__":
    app.run(debug=True)
