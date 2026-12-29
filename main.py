
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.linear_model import LogisticRegression
import joblib

database_name = "/Users/noahjsblanchard/Documents/University/Computer science/GitHub/IBS-ML-Diagnoses/patient_database.csv"

database = pd.read_csv(database_name)


X = database.drop(columns=[
    "participant_id",
    "ibs_label",
    "ibs_subtype_proxy"
])


y = database["ibs_subtype_proxy"]
X = pd.get_dummies(X, dtype=int)


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


model = LogisticRegression(max_iter=2000)
model.fit(X_train, y_train)


predictions = model.predict(X_test)

joblib.dump(model, "ibs_multiclass_model.pkl")


