import pandas as pd

data = pd.read_csv("/Users/noahjsblanchard/Documents/University/Computer science/GitHub/IBS-ML-Diagnoses/patient_database.csv")



X = data.drop(columns=[
    "participant_id",
    "ibs_label",
    "ibs_subtype_proxy"
], errors="ignore")

y = data["ibs_label"]

