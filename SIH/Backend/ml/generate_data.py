"""
Generate a synthetic but more realistic disease-symptom dataset.
- Diseases share overlapping symptoms
- Common diseases have more samples than rare ones
- Symptoms assigned probabilistically
"""

import pandas as pd
import numpy as np
import random

# Define diseases with symptom probabilities
DISEASES = {
    "Flu": {
        "fever": 0.9, "cough": 0.8, "sore_throat": 0.7, "fatigue": 0.6,
        "headache": 0.5, "vomiting": 0.1, "diarrhea": 0.05
    },
    "Common Cold": {
        "fever": 0.3, "cough": 0.8, "sore_throat": 0.6, "runny_nose": 0.9,
        "fatigue": 0.4, "headache": 0.2
    },
    "Pneumonia": {
        "fever": 0.85, "cough": 0.9, "shortness_of_breath": 0.8, "chest_pain": 0.6,
        "fatigue": 0.7, "headache": 0.4
    },
    "Migraine": {
        "headache": 0.95, "nausea": 0.7, "sensitivity_to_light": 0.8, "vomiting": 0.4,
        "fever": 0.05, "cough": 0.0
    },
    "Diabetes": {
        "frequent_urination": 0.8, "excessive_thirst": 0.85, "fatigue": 0.7,
        "weight_loss": 0.6, "blurred_vision": 0.5
    },
    "Hypertension": {
        "headache": 0.5, "dizziness": 0.6, "blurred_vision": 0.4,
        "chest_pain": 0.3, "shortness_of_breath": 0.3
    },
    "COVID-19": {
        "fever": 0.8, "cough": 0.8, "sore_throat": 0.6, "shortness_of_breath": 0.7,
        "loss_of_smell": 0.85, "fatigue": 0.6, "headache": 0.5
    },
    "Asthma": {
        "shortness_of_breath": 0.9, "wheezing": 0.85, "cough": 0.6,
        "chest_tightness": 0.8, "fatigue": 0.4
    }
}

# Control dataset size (bigger = more rows)
TOTAL_ROWS = 50000

# Make common diseases appear more often
DISEASE_WEIGHTS = {
    "Flu": 0.2,
    "Common Cold": 0.25,
    "Pneumonia": 0.1,
    "Migraine": 0.1,
    "Diabetes": 0.1,
    "Hypertension": 0.1,
    "COVID-19": 0.1,
    "Asthma": 0.05
}

# Collect all unique symptoms
SYMPTOMS = sorted({s for d in DISEASES.values() for s in d.keys()})

def generate_patient(disease: str):
    probs = DISEASES[disease]
    row = {sym: 0 for sym in SYMPTOMS}
    for sym, p in probs.items():
        row[sym] = int(random.random() < p)
    return row

def main():
    rows = []
    diseases = list(DISEASES.keys())
    weights = [DISEASE_WEIGHTS[d] for d in diseases]

    for _ in range(TOTAL_ROWS):
        disease = random.choices(diseases, weights=weights, k=1)[0]
        patient = generate_patient(disease)
        patient["Disease"] = disease
        rows.append(patient)

    df = pd.DataFrame(rows)
    df = df[["Disease"] + SYMPTOMS]  # put Disease first
    df.to_csv("ml/disease_symptoms_realistic.csv", index=False)
    print(f"✅ Dataset saved to ml/disease_symptoms_realistic.csv")
    print(f" - Rows: {len(df)}")
    print(f" - Diseases: {df['Disease'].nunique()}")
    print(f" - Symptoms: {len(SYMPTOMS)}")

if __name__ == "__main__":
    main()
