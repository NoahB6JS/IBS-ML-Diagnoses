import pandas as pd
import joblib


model = joblib.load("ibs_model.pkl")

#Play around with these stats before UI
patient = pd.DataFrame([{
    "age_years": 20,
    "sex": "Male",
    "abdominal_pain_frequency": 0,
    "abdominal_pain_severity": 0,
    "bloating_frequency": 4,
    "bowel_movements_per_week": 15,
    "bristol_stool_type": 4,
    "pain_related_to_bowel_movements": 3,
    "change_in_stool_frequency": 2,
    "change_in_stool_appearance": 2,
    "symptom_duration_months": 12
}])



patient = patient.drop(columns=["participant_id", "ibs_label", "ibs_subtype_proxy"],errors="ignore")


patient = pd.get_dummies(patient, dtype=int)
patient = patient.reindex(columns=model.feature_names_in_,fill_value=0)

##############################################################
prediction = model.predict(patient) #Final prediction

if prediction[0] == 1: #        1:positive, 0:negative
    print("Prediction: IBS positive")
else:
    print("Prediction: IBS negative")