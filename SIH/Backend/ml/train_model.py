"""
Train MLP and XGBoost, compare them with Accuracy, Precision, Recall, F1.
"""

import numpy as np
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout
from tensorflow.keras.utils import to_categorical
import xgboost as xgb
import joblib

from apps.core.config import ARTIFACT_DIR

ART_DIR = Path(ARTIFACT_DIR)

# Load preprocessed data
X = np.load(ART_DIR / "X.npy")
y = np.load(ART_DIR / "y.npy")

num_classes = len(set(y))
input_dim = X.shape[1]

# Train/Val split
X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

# -------------------------
# 1. MLP Neural Net
# -------------------------
y_train_cat = to_categorical(y_train, num_classes)
y_val_cat = to_categorical(y_val, num_classes)

mlp = Sequential()
mlp.add(Dense(512, activation="relu", input_shape=(input_dim,)))
mlp.add(Dropout(0.3))
mlp.add(Dense(256, activation="relu"))
mlp.add(Dropout(0.2))
mlp.add(Dense(num_classes, activation="softmax"))

mlp.compile(optimizer="adam", loss="categorical_crossentropy", metrics=["accuracy"])

mlp.fit(X_train, y_train_cat, epochs=10, batch_size=256,
        validation_data=(X_val, y_val_cat), verbose=2)

# Evaluate on validation
y_pred_mlp = mlp.predict(X_val).argmax(axis=1)
print("\n[MLP] Classification Report:")
print(classification_report(y_val, y_pred_mlp, digits=4))

mlp.save(ART_DIR / "disease_model_mlp.h5")

# -------------------------
# 2. XGBoost
# -------------------------
dtrain = xgb.DMatrix(X_train, label=y_train)
dval = xgb.DMatrix(X_val, label=y_val)

params = {
    "objective": "multi:softmax",
    "num_class": num_classes,
    "eval_metric": "mlogloss",
    "max_depth": 8,
    "eta": 0.1,
    "subsample": 0.8,
    "colsample_bytree": 0.8,
}

xgb_model = xgb.train(params, dtrain, num_boost_round=200, evals=[(dval, "val")], verbose_eval=50)

y_pred_xgb = xgb_model.predict(dval)

print("\n[XGBoost] Classification Report:")
print(classification_report(y_val, y_pred_xgb, digits=4))

joblib.dump(xgb_model, ART_DIR / "disease_model_xgb.pkl")

# -------------------------
# 3. Save best model choice
# -------------------------
mlp_acc = accuracy_score(y_val, y_pred_mlp)
xgb_acc = accuracy_score(y_val, y_pred_xgb)

if xgb_acc >= mlp_acc:
    print("✅ XGBoost chosen as default model")
    with open(ART_DIR / "model_choice.txt", "w") as f:
        f.write("xgb")
else:
    print("✅ MLP chosen as default model")
    with open(ART_DIR / "model_choice.txt", "w") as f:
        f.write("mlp")
