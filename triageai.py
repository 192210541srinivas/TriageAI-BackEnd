import joblib
import pandas as pd

import numpy as np

# Load model
model = joblib.load("triage_model_final.pkl")



importances = model.feature_importances_

feature_names = [
    'age', 'heart_rate', 'systolic_bp', 'diastolic_bp',
    'spo2', 'temperature', 'respiratory_rate', 'avpu',
    'symptom_score', 'trauma_score', 'age_score',
    'history_score', 'allergy_score', 'spo2_score'
]

# Get top 3 important features
indices = np.argsort(importances)[-3:][::-1]

reasons = [feature_names[i] for i in indices]


# ---------------- SCORING ---------------- #

def age_score(age):
    if age <= 12:
        return 3
    elif age <= 40:
        return 1
    elif age <= 60:
        return 3
    else:
        return 8   # 🔥 increase from 5 → 8


def avpu_score(a):
    a = str(a).lower()
    if a == "alert": return 4
    elif a == "verbal": return 6   # 🔥 increase
    elif a == "pain": return 8
    else: return 10


def symptom_score(s):
    s = str(s)
    score = 0
    if "Chest Pain" in s: score += 12
    if "Shortness of Breath" in s: score += 12
    if "Loss of Consciousness" in s: score += 15
    if "Confusion" in s: score += 10
    if "Severe Headache" in s: score += 6
    if "Abdominal Pain" in s: score += 5
    if "Fever" in s: score += 4
    if "Dizziness" in s: score += 5
    if "Cough" in s: score += 2
    if "Fatigue" in s: score += 2
    if "Rash" in s: score += 1
    return score


def trauma_score(t):
    t = str(t)
    score = 0
    if "Penetrating Trauma" in t: score += 15
    if "Burns" in t: score += 12
    if "Blunt Force Trauma" in t: score += 10
    if "Acute Stress" in t: score += 5
    if "PTSD" in t: score += 4
    return score


def history_score(h):
    h = str(h)
    score = 0
    if "Heart Disease" in h: score += 10
    if "Stroke" in h: score += 10
    if "COPD" in h: score += 8
    if "Kidney Disease" in h: score += 8
    if "Cancer" in h: score += 8
    if "Seizures" in h: score += 8
    if "Asthma" in h: score += 6
    if "Diabetes" in h: score += 5
    if "Hypertension" in h: score += 4
    return score


def allergy_score(a):
    a = str(a)
    score = 0
    if "Penicillin" in a: score += 6
    if "Drug" in a: score += 5
    if "NSAIDs" in a: score += 5
    if "Latex" in a: score += 4
    if "Food" in a: score += 3
    return score

def spo2_score(spo2):
    if spo2 >= 95:
        return 0
    elif spo2 >= 90:
        return 4   # 🔥 increase
    else:
        return 8   # 🔥 increase


# ---------------- PREDICTION ---------------- #

def predict_triage(p):



    features = pd.DataFrame([[
        p.age,
        p.heart_rate,
        p.bp_systolic,
        p.bp_diastolic,
        p.spo2,
        p.temperature,
        p.respiratory_rate,
        avpu_score(p.avpu),
        symptom_score(p.symptoms),
        trauma_score(p.trauma_types),
        age_score(p.age),
        history_score(p.medical_history),
        allergy_score(p.allergies),
        spo2_score(p.spo2)
    ]], columns=[
        'age', 'heart_rate', 'systolic_bp', 'diastolic_bp',
        'spo2', 'temperature', 'respiratory_rate', 'avpu',
        'symptom_score', 'trauma_score', 'age_score',
        'history_score', 'allergy_score', 'spo2_score'
    ])

    print("DEBUG FEATURES:", features)

    pred = model.predict(features)[0]

    proba = model.predict_proba(features)[0]
    confidence = round(max(proba) * 100, 2)

    mapping = {
        0: "NON-URGENT",
        1: "URGENT",
        2: "CRITICAL"
    }
    

    proba = model.predict_proba(features)[0]

    confidence = round(max(proba) * 100, 2)

    proba = model.predict_proba(features)[0]

    # index: 0 = NON-URGENT, 1 = URGENT, 2 = CRITICAL
    critical_prob = proba[2]

    risk_score = round(
        (proba[2] * 100) +   # CRITICAL full weight
        (proba[1] * 50),     # URGENT half weight
        2
    )

    return mapping[pred], risk_score, proba.tolist(), reasons