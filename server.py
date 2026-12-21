
# Run with: python server.py
# Open: http://localhost:5000

import csv
import os
import joblib
import pandas as pd

from flask import Flask, request, send_from_directory, jsonify

COLUMNS = [
    "age_years",
    "sex",
    "abdominal_pain_frequency",
    "abdominal_pain_severity",
    "bloating_frequency",
    "bowel_movements_per_week",
    "bristol_stool_type",
    "pain_related_to_bowel_movements",
    "change_in_stool_frequency",
    "change_in_stool_appearance",
    "symptom_duration_months"
]

FILE = "responses.csv"

# Load the trained multiclass model
model = joblib.load("ibs_multiclass_model.pkl")

app = Flask(__name__)


@app.get("/")
def index():
    return send_from_directory(".", "index.html")


@app.post("/submit")
def submit():

    data = request.get_json(force=True)

    # Check all required inputs exist
    if any(c not in data for c in COLUMNS):
        return jsonify(error="missing fields"), 400

    # Save website answers
    new = not os.path.exists(FILE) or os.path.getsize(FILE) == 0

    with open(FILE, "a", newline="") as f:
        w = csv.writer(f)

        if new:
            w.writerow(COLUMNS)

        w.writerow([data[c] for c in COLUMNS])

    # Map website names to training dataset names
    patient_data = {
        "age_years": data["age_years"],
        "sex": data["sex"],
        "abdominal_pain_days_per_week": data["abdominal_pain_frequency"],
        "abdominal_pain_severity_0_10": data["abdominal_pain_severity"],
        "bloating_days_per_week": data["bloating_frequency"],
        "bowel_movements_per_week": data["bowel_movements_per_week"],
        "usual_bristol_stool_type_1_7": data["bristol_stool_type"],
        "pain_related_to_defecation": data["pain_related_to_bowel_movements"],
        "change_in_stool_frequency": data["change_in_stool_frequency"],
        "change_in_stool_form": data["change_in_stool_appearance"],
        "symptom_duration_months": data["symptom_duration_months"]
    }

    # Create patient DataFrame
    patient = pd.DataFrame([patient_data])

    # One-hot encode categorical features
    patient = pd.get_dummies(patient, dtype=int)

    # Match model training columns
    patient = patient.reindex(
        columns=model.feature_names_in_,
        fill_value=0
    )

    # Debug output
    print("\nPATIENT INPUT:")
    print(patient.to_string())

    print("\nMODEL CLASSES:")
    print(model.classes_)

    # Generate prediction
    prediction = model.predict(patient)

    result = str(prediction[0])

    print("\nPREDICTION:", result)

    return jsonify(ok=True, result=result)


if __name__ == "__main__":
    app.run(debug=True)
