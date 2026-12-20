import pandas as pd
import joblib

#loading database
model = joblib.load("ibs_model.pkl")
database_name = "/Users/noahjsblanchard/Documents/University/Computer science/GitHub/IBS-ML-Diagnoses/patient_database.csv"
data = pd.read_csv(database_name)


patient = data.iloc[[0]]


patient = patient.drop(columns=["participant_id", "ibs_label", "ibs_subtype_proxy"],errors="ignore")


patient = pd.get_dummies(patient, dtype=int)
patient = patient.reindex(columns=model.feature_names_in_,fill_value=0)





##############################################################
prediction = model.predict(patient) #Final prediction

if prediction[0] == 1:
    print("Prediction: IBS positive")
else:
    print("Prediction: IBS negative")