"""
Preprocess dataset: convert Yes/No -> 0/1, encode diseases, 
compute mutual information, and save artifacts.
"""

import pandas as pd
import numpy as np
import joblib
from sklearn.preprocessing import LabelEncoder
from sklearn.feature_selection import mutual_info_classif
from pathlib import Path
from apps.core.config import ARTIFACT_DIR, ML_DATA_PATH
  
ART_DIR = Path(ARTIFACT_DIR)
ART_DIR.mkdir(parents=True, exist_ok=True)

IN_FILE = Path(ML_DATA_PATH)

def conv(v):
    if pd.isna(v):
        return 0
    if isinstance(v, str):
        s = v.strip().lower()
        if s in ['yes', '1', 'true', 'y', 't']:
            return 1
        return 0
    return 1 if v else 0

def main():
    print("Loading dataset:", IN_FILE)
    df = pd.read_csv(IN_FILE)

    # Ensure first column is disease
    if 'Disease' not in df.columns:
        first = df.columns[0]
        df = df.rename(columns={first: 'Disease'})

    disease_col = 'Disease'
    symptom_cols = [c for c in df.columns if c != disease_col]

    # Convert Yes/No to 1/0
    for c in symptom_cols:
        df[c] = df[c].apply(conv)

    le = LabelEncoder()
    y = le.fit_transform(df[disease_col].values)
    X = df[symptom_cols].values.astype(np.int8)

    # Mutual Information for question policy
    mi = mutual_info_classif(X, y, discrete_features=True)
    mi_series = pd.Series(mi, index=symptom_cols).sort_values(ascending=False)

    # Save artifacts
    np.save(ART_DIR / "X.npy", X)
    np.save(ART_DIR / "y.npy", y)
    joblib.dump(le, ART_DIR / "label_encoder.pkl")
    joblib.dump(symptom_cols, ART_DIR / "symptom_list.pkl")
    joblib.dump(mi_series, ART_DIR / "symptom_mi.pkl")

    print("Saved artifacts to", ART_DIR)

if __name__ == "__main__":
    main()
