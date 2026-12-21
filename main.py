
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.linear_model import LogisticRegression
import joblib

database_name = "/Users/noahjsblanchard/Documents/University/Computer science/GitHub/IBS-ML-Diagnoses/patient_database.csv"

database = pd.read_csv(database_name)

# 1. Define the input features
X = database.drop(columns=[
    "participant_id",
    "ibs_label",
    "ibs_subtype_proxy"
])

# 2. Define the new target
y = database["ibs_subtype_proxy"]

# 3. Convert categorical input features into numerical values
X = pd.get_dummies(X, dtype=int)

# 4. Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 5. Train the multiclass model
model = LogisticRegression(max_iter=2000)

model.fit(X_train, y_train)

# 6. Make predictions
predictions = model.predict(X_test)

# 7. Evaluate the model
print("Accuracy:", accuracy_score(y_test, predictions))

print("\nClassification Report:")
print(classification_report(y_test, predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(
    y_test,
    predictions,
    labels=model.classes_
))

# 8. Save the model
joblib.dump(model, "ibs_multiclass_model.pkl")
