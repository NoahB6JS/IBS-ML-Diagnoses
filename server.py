

import csv
import os
import joblib
import pandas as pd

from probability_charts import create_graph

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

model = joblib.load("ibs_multiclass_model.pkl")

def ibs_prob(patient):
        
        probabilities = model.predict_proba(patient)[0]

        probability_data = {
        str(label): round(float(prob) * 100, 2)
        for label, prob in zip(model.classes_, probabilities) }
        print("PROBABILITY CALCULATED")
        return probability_data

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

   
    patient = pd.DataFrame([patient_data])
    
    patient = pd.get_dummies(patient, dtype=int)

    
    patient = patient.reindex(
        columns=model.feature_names_in_,
        fill_value=0
    )

    
    
    

   
    prediction = model.predict(patient)
    diagnoses = str(prediction[0])
    if diagnoses == "Not_IBS_by_simulated_RomeIV":
        result = ("Your results suggest you dont have IBS")
    elif diagnoses == "IBS-C":
        result = ("Your results suggest you have IBS-C")
    elif diagnoses == "IBS-D":
        result = ("Your results suggest you have IBS-D")
    elif diagnoses == "IBS-U":
        result = ("Your results suggest you have IBS-U")
    elif diagnoses == "IBS-M":
        result = ("Your results suggest you have IBS-M")   
    else:
        result = ("ERROR")

    probability_data = ibs_prob(patient)

    create_graph(probability_data)
    
    return jsonify(result=result,probabilities=probability_data,graph_url="/static/probability_graph.png")


if __name__ == "__main__":
    app.run(debug=True)


