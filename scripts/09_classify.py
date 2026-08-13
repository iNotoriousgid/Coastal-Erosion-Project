import os
import numpy as np
import geopandas as gpd
import pandas as pd

OUT = os.path.expanduser("~/suffolk_cvi/outputs")
seg = gpd.read_file(os.path.join(OUT, "segments_indicators.gpkg"))
print("Frontages:", len(seg))

# --- normalise each indicator to 1 (low) .. 3 (high vulnerability) ---
def rank_retreat(v):
    if v < 0.5:  return 1
    if v <= 2.0: return 2
    return 3
def rank_elev(v):          # lower elevation = higher vulnerability
    if v > 10: return 1
    if v >= 5: return 2
    return 3
def rank_slope(v):         # gentler slope = higher vulnerability (low-lying)
    if v > 5:   return 1
    if v >= 2:  return 2
    return 3

seg["r_retreat"] = seg["retreat_m_yr"].apply(rank_retreat)
seg["r_elev"]    = seg["mean_elev"].apply(rank_elev)
seg["r_slope"]   = seg["mean_slope"].apply(rank_slope)
# r_geol already present (2 or 3)

R = ["r_geol", "r_retreat", "r_elev", "r_slope"]

# --- three weighting scenarios (4-indicator, renormalised to sum 1) ---
SCEN = {
    "W1_baseline":     {"r_geol":0.30, "r_retreat":0.30, "r_elev":0.24, "r_slope":0.16},
    "W2_equal":        {"r_geol":0.25, "r_retreat":0.25, "r_elev":0.25, "r_slope":0.25},
    "W3_physical_geol":{"r_geol":0.40, "r_retreat":0.30, "r_elev":0.20, "r_slope":0.10},
}

def classify(score):       # composite in [1,3] -> Low/Med/High by equal thirds
    if score < 1.667: return "Low"
    if score < 2.334: return "Medium"
    return "High"

for name, w in SCEN.items():
    seg[f"cvi_{name}"] = sum(w[k]*seg[k] for k in R)
    seg[f"cls_{name}"] = seg[f"cvi_{name}"].apply(classify)

print("\n=== Vulnerability class counts by scenario ===")
for name in SCEN:
    print(f"\n{name}:")
    print(seg[f"cls_{name}"].value_counts().reindex(["Low","Medium","High"]).to_string())

print("\n=== Mean baseline CVI by place ===")
print(seg.groupby("place")["cvi_W1_baseline"].mean().round(2).sort_values(ascending=False).to_string())

print("\n=== Baseline class by place ===")
print(pd.crosstab(seg["place"], seg["cls_W1_baseline"])
      .reindex(columns=["Low","Medium","High"], fill_value=0).to_string())

seg.to_file(os.path.join(OUT, "segments_classified.gpkg"), driver="GPKG")
keep = ["frontageid","place","def_type","retreat_m_yr","mean_elev","mean_slope","lex_d"] \
       + R + [f"cvi_{n}" for n in SCEN] + [f"cls_{n}" for n in SCEN]
seg[keep].to_csv(os.path.join(OUT, "segments_classified.csv"), index=False)
print("\nSaved: segments_classified.gpkg + .csv")
