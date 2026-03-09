import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, MultiLabelBinarizer
from sklearn.linear_model import LogisticRegression

# Load dataset
df = pd.read_csv("triage_500_full.csv")

# --------------------------
# Encode AVPU
# --------------------------
avpu_map = {
    "Alert": 0,
    "Pain": 1,
    "Unresponsive": 2
}
df["avpu"] = df["avpu"].map(avpu_map)

# --------------------------
# Convert text columns to list format
# --------------------------
df["symptoms"] = df["symptoms"].apply(lambda x: x.split(", "))
df["trauma_types"] = df["trauma_types"].apply(lambda x: [x])
df["medical_history"] = df["medical_history"].apply(lambda x: [x])
df["allergies"] = df["allergies"].apply(lambda x: [x])
df["current_medications"] = df["current_medications"].apply(lambda x: [x])

# --------------------------
# One-Hot Encoding
# --------------------------
mlb_symptoms = MultiLabelBinarizer()
mlb_trauma = MultiLabelBinarizer()
mlb_history = MultiLabelBinarizer()
mlb_allergies = MultiLabelBinarizer()
mlb_meds = MultiLabelBinarizer()

symptoms_df = pd.DataFrame(
    mlb_symptoms.fit_transform(df["symptoms"]),
    columns=mlb_symptoms.classes_
)

trauma_df = pd.DataFrame(
    mlb_trauma.fit_transform(df["trauma_types"]),
    columns=mlb_trauma.classes_
)

history_df = pd.DataFrame(
    mlb_history.fit_transform(df["medical_history"]),
    columns=mlb_history.classes_
)

allergy_df = pd.DataFrame(
    mlb_allergies.fit_transform(df["allergies"]),
    columns=mlb_allergies.classes_
)

meds_df = pd.DataFrame(
    mlb_meds.fit_transform(df["current_medications"]),
    columns=mlb_meds.classes_
)

# --------------------------
# Combine All Features
# --------------------------
df_numeric = df[[
    "age","systolic","diastolic",
    "heart_rate","spo2",
    "temperature","respiratory_rate","avpu"
]]

X = pd.concat([
    df_numeric,
    symptoms_df,
    trauma_df,
    history_df,
    allergy_df,
    meds_df
], axis=1)

y = df["case_type"]

# --------------------------
# Encode Target
# --------------------------
encoder = LabelEncoder()
y_encoded = encoder.fit_transform(y)

# --------------------------
# Train Model
# --------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded,
    test_size=0.2,
    stratify=y_encoded,
    random_state=42
)

model = LogisticRegression(max_iter=3000)
model.fit(X_train, y_train)

print("Accuracy:", model.score(X_test, y_test))

# --------------------------
# Save Everything
# --------------------------
joblib.dump(model, "triage_model.pkl")
joblib.dump(encoder, "label_encoder.pkl")
joblib.dump(mlb_symptoms, "mlb_symptoms.pkl")
joblib.dump(mlb_trauma, "mlb_trauma.pkl")
joblib.dump(mlb_history, "mlb_history.pkl")
joblib.dump(mlb_allergies, "mlb_allergies.pkl")
joblib.dump(mlb_meds, "mlb_meds.pkl")

print("Model trained with ALL text features successfully!")