import os
import numpy as np
import geopandas as gpd
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import LeaveOneGroupOut, cross_val_predict
from sklearn.metrics import accuracy_score, cohen_kappa_score, confusion_matrix

OUT = os.path.expanduser("~/suffolk_cvi/outputs")
seg = gpd.read_file(os.path.join(OUT, "segments_final.gpkg"))

# --- external target: Brooks & Spencer high/low retreat by place ---
BS = {"COV":3.49, "BEN":2.90, "SWD":2.33, "DUN":0.90, "MIN":0.90}
seg["bs_rate"] = seg["place"].map(BS)
data = seg.dropna(subset=["bs_rate"]).copy()
data["target"] = (data["bs_rate"] > 1.5).astype(int)   # 1 = high retreat

FEATURES = ["r_geol", "r_retreat", "r_elev", "r_slope"]
X = data[FEATURES].values
y = data["target"].values
groups = data["place"].values   # spatial blocks = places

print(f"Samples: {len(data)} frontages across {data['place'].nunique()} places")
print(f"Target balance: high={y.sum()}, low={(y==0).sum()}")
print(f"Features: {FEATURES}\n")

# --- spatial cross-validation: leave-one-PLACE-out ---
rf = RandomForestClassifier(n_estimators=500, random_state=42,
                            class_weight="balanced")
logo = LeaveOneGroupOut()
y_pred = cross_val_predict(rf, X, y, groups=groups, cv=logo)

acc = accuracy_score(y, y_pred)
kappa = cohen_kappa_score(y, y_pred)
print("=== Spatial (leave-one-place-out) cross-validation ===")
print(f"Accuracy: {acc:.3f}")
print(f"Cohen's kappa: {kappa:.3f}")
print("Confusion matrix [rows=true, cols=pred], 0=low 1=high:")
print(confusion_matrix(y, y_pred))

# --- feature importance from full-data fit ---
rf.fit(X, y)
imp = pd.Series(rf.feature_importances_, index=FEATURES).sort_values(ascending=False)
print("\n=== Learned feature importance (RF) ===")
print(imp.round(3).to_string())

# --- compare to expert weights (baseline W1) ---
W1 = {"r_geol":0.30, "r_retreat":0.30, "r_elev":0.24, "r_slope":0.16}
cmp = pd.DataFrame({
    "expert_weight_W1": pd.Series(W1),
    "rf_importance": imp,
}).round(3)
cmp["rank_expert"] = cmp["expert_weight_W1"].rank(ascending=False).astype(int)
cmp["rank_rf"] = cmp["rf_importance"].rank(ascending=False).astype(int)
print("\n=== Expert weighting vs RF-learned importance ===")
print(cmp.to_string())

data["rf_pred"] = y_pred
data[["frontageid","place","bs_rate","target","rf_pred"]+FEATURES]\
    .to_csv(os.path.join(OUT, "rf_audit.csv"), index=False)
imp.to_csv(os.path.join(OUT, "rf_importance.csv"))
print("\nSaved: rf_audit.csv + rf_importance.csv")
