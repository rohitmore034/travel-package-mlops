
import pandas as pd
from pathlib import Path
import joblib
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
# Minimal training script for CI - adapt as needed
df = pd.read_csv("master/data/train.csv")
X = df.drop(columns=["ProdTaken"])
y = df["ProdTaken"]
model = XGBClassifier(use_label_encoder=False, eval_metric='logloss', random_state=42)
model.fit(X, y)
Path("models").mkdir(parents=True, exist_ok=True)
joblib.dump(model, "models/best_model.pkl")
print("Trained and saved models/best_model.pkl")
