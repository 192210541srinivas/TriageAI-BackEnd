import joblib
import pandas as pd

# Load model and encoders
model = joblib.load("triage_model.pkl")
encoder = joblib.load("label_encoder.pkl")

mlb_symptoms = joblib.load("mlb_symptoms.pkl")
mlb_trauma = joblib.load("mlb_trauma.pkl")
mlb_history = joblib.load("mlb_history.pkl")
mlb_allergies = joblib.load("mlb_allergies.pkl")
mlb_meds = joblib.load("mlb_meds.pkl")


def classify_case(vitals):

    explanation = []

    # -----------------------
    # Encode AVPU
    # -----------------------
    avpu_map = {
        "Alert": 0,
        "Pain": 1,
        "Unresponsive": 2
    }

    avpu_value = avpu_map.get(vitals.get("avpu", "Alert"), 0)

    # -----------------------
    # Prepare Numerical
    # -----------------------
    numeric_df = pd.DataFrame([{
        "age": vitals.get("age", 0),
        "systolic": vitals["systolic"],
        "diastolic": vitals["diastolic"],
        "heart_rate": vitals["heart_rate"],
        "spo2": vitals["spo2"],
        "temperature": vitals["temperature"],
        "respiratory_rate": vitals["respiratory_rate"],
        "avpu": avpu_value
    }])

    # -----------------------
    # Encode Text Columns
    # -----------------------
    symptoms = vitals.get("symptoms") or []
    if isinstance(symptoms, str):
        symptoms = [symptoms]

    trauma = vitals.get("trauma_types") or []
    if isinstance(trauma, str):
        trauma = [trauma]

    history = vitals.get("medical_conditions") or []
    if isinstance(history, str):
        history = [history]

    allergies = vitals.get("allergies")
    allergies = [allergies] if allergies else []

    meds = vitals.get("current_medications")
    meds = [meds] if meds else []

    symptoms_df = pd.DataFrame(
        mlb_symptoms.transform([symptoms]),
        columns=mlb_symptoms.classes_
    )

    trauma_df = pd.DataFrame(
        mlb_trauma.transform([trauma]),
        columns=mlb_trauma.classes_
    )

    history_df = pd.DataFrame(
        mlb_history.transform([history]),
        columns=mlb_history.classes_
    )

    allergy_df = pd.DataFrame(
        mlb_allergies.transform([allergies]),
        columns=mlb_allergies.classes_
    )

    meds_df = pd.DataFrame(
        mlb_meds.transform([meds]),
        columns=mlb_meds.classes_
    )

    # -----------------------
    # Combine All Features
    # -----------------------
    X = pd.concat([
        numeric_df,
        symptoms_df,
        trauma_df,
        history_df,
        allergy_df,
        meds_df
    ], axis=1)

    # -----------------------
    # ML Prediction
    # -----------------------
    probabilities = model.predict_proba(X)[0]
    classes = encoder.classes_

    prob_dict = {
        classes[i]: float(probabilities[i])
        for i in range(len(classes))
    }

    explanation.append("Base risk derived from ML model.")

    critical_prob = prob_dict.get("CRITICAL", 0)
    urgent_prob = prob_dict.get("URGENT", 0)

    risk_score = round((critical_prob * 100) + (urgent_prob * 60))

    # -----------------------
    # HARD OVERRIDES
    # -----------------------

    if vitals["spo2"] < 85:
        risk_score = 100
        explanation.append("Override: Severe hypoxia")

    if vitals["heart_rate"] > 160:
        risk_score = 95
        explanation.append("Override: Extreme tachycardia")

    if "Loss of Consciousness" in symptoms:
        risk_score = 100
        explanation.append("Loss of Consciousness")

    if "Chest Pain" in symptoms and "Heart Disease" in history:
        risk_score = 100
        explanation.append("Chest Pain + Heart Disease")

    risk_score = min(risk_score, 100)

    if risk_score >= 90:
        final_prediction = "CRITICAL"
    elif risk_score >= 50:
        final_prediction = "URGENT"
    else:
        final_prediction = "NON-URGENT"

    # -----------------------
    # Risk Analysis Section
    # -----------------------

    explanation.append("----- AI RISK SCORE ANALYSIS -----")

    explanation.append(f"Overall Risk Score: {risk_score}%")

    # Vitals contribution
    vitals_score = round(prob_dict.get("CRITICAL", 0) * 100)
    explanation.append(f"Vitals Impact Score: {vitals_score}%")

    # Symptoms contribution
    if symptoms:
        explanation.append(f"Symptoms Impact: {len(symptoms)} symptom(s) detected")

    # Medical history contribution
    if history:
        explanation.append(f"Medical History Impact: {', '.join(history)}")

    # Override reason already added earlier

    explanation.append("----- WHY THIS DECISION -----")

    if final_prediction == "CRITICAL":
        explanation.append(
            "This case was classified as CRITICAL due to life-threatening abnormalities "
            "in vital signs and/or high-risk symptom combinations requiring immediate intervention."
        )

    elif final_prediction == "URGENT":
        explanation.append(
            "This case was classified as URGENT due to moderate physiological instability "
            "that requires prompt medical attention."
        )

    else:
        explanation.append(
            "This case was classified as NON-URGENT because vital signs are stable "
            "and no immediate high-risk conditions were identified."
        )

    explanation.append(f"Probabilities: {prob_dict}")
    explanation.append(f"Final Category: {final_prediction}")

    # -----------------------
    # Risk Factor Breakdown
    # -----------------------

    risk_analysis = {
        "vitals_score": round(prob_dict.get("CRITICAL", 0) * 100),
        "symptom_score": 0,
        "history_score": 0
    }

    # Simple logic scoring (customizable)
    if symptoms:
        risk_analysis["symptom_score"] = min(95, 40 + len(symptoms) * 10)

    if history:
        risk_analysis["history_score"] = min(90, 30 + len(history) * 15)

    # -----------------------
    # Why This Decision Text
    # -----------------------

    why_text = ""

    if final_prediction == "CRITICAL":
        why_text = (
            "The AI model classified this case as CRITICAL due to "
            "multiple high-risk clinical indicators suggesting "
            "potential life-threatening instability requiring immediate intervention."
        )
    elif final_prediction == "URGENT":
        why_text = (
            "The AI model classified this case as URGENT due to "
            "moderate physiological instability and concerning symptoms "
            "that require prompt medical evaluation."
        )
    else:
        why_text = (
            "The AI model classified this case as NON-URGENT as "
            "vital signs are stable and no immediate high-risk factors "
            "were detected."
        )

    # -----------------------
    # Final Structured Response
    # -----------------------

    return {
        "case_type": final_prediction,
        "risk_score": risk_score,
        "probabilities": prob_dict,
        "risk_analysis": risk_analysis,
        "why_this_decision": why_text,
        "explanation": explanation
    }