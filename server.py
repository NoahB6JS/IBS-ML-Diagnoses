# Run with:  python server.py   then open http://localhost:5000
import csv, os
import joblib
import pandas as pd
from flask import Flask, request, send_from_directory, jsonify

COLUMNS = ["age_years","sex","abdominal_pain_frequency","abdominal_pain_severity",
           "bloating_frequency","bowel_movements_per_week","bristol_stool_type",
           "pain_related_to_bowel_movements","change_in_stool_frequency",
           "change_in_stool_appearance","symptom_duration_months"]
FILE = "responses.csv"

model = joblib.load("ibs_model.pkl")      # loaded once when the server starts

app = Flask(__name__)

@app.get("/")
def index():
    return send_from_directory(".", "index.html")

@app.post("/submit")
def submit():
    data = request.get_json(force=True)
    if any(c not in data for c in COLUMNS):
        return jsonify(error="missing fields"), 400

    # 1. save the answers
    new = not os.path.exists(FILE) or os.path.getsize(FILE) == 0
    with open(FILE, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(COLUMNS)
        w.writerow([data[c] for c in COLUMNS])

    # 2. run the model on this visitor's answers
    patient = pd.DataFrame([data])
    patient = patient.drop(columns=["participant_id", "ibs_label", "ibs_subtype_proxy"], errors="ignore")
    patient = pd.get_dummies(patient, dtype=int)
    patient = patient.reindex(columns=model.feature_names_in_, fill_value=0)

    prediction = model.predict(patient)
    if prediction[0] == 1:
        result = ("Your answers match the pattern seen in IBS. "
                  "Booking an appointment with your GP is recommened to discuss your symptoms.")
    else:
        result = ("Your answers suggest IBS is unlikely, but this does not rule it out. "
                  "If your symptoms continue or worry you, please speak to your GP.")
    return jsonify(ok=True, result=result)

if __name__ == "__main__":
    app.run(debug=True)
