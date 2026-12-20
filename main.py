import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.linear_model import LogisticRegression
import joblib

#stating file name and reading csv 
database_name = "/Users/noahjsblanchard/Documents/University/Computer science/GitHub/IBS-ML-Diagnoses/patient_database.csv"
database = pd.read_csv(database_name)



X = database.drop(columns=[
    "participant_id",
    "ibs_label",
    "ibs_subtype_proxy"
], errors="ignore")


y = database["ibs_label"]
X = pd.get_dummies(X, dtype=int)


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)




model = LogisticRegression(max_iter=1000) #1000 iterations for strongest precision
model.fit(X_train, y_train)




predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)
print(accuracy)




#Save model for later
joblib.dump(model, "ibs_tested_model.pkl")


