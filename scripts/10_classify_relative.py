import os
import numpy as np
import geopandas as gpd
import pandas as pd

OUT = os.path.expanduser("~/suffolk_cvi/outputs")
seg = gpd.read_file(os.path.join(OUT, "segments_classified.gpkg"))
print("Frontages:", len(seg))

# relative (quantile) classification of the baseline composite CVI
score = seg["cvi_W1_baseline"]
# terciles of THIS frontage -> Low / Medium / High relative bands
q1, q2 = score.quantile([1/3, 2/3])
print(f"\nBaseline CVI range: {score.min():.2f} - {score.max():.2f}")
print(f"Tercile breaks: Low < {q1:.2f} <= Medium < {q2:.2f} <= High")

def rel_class(v):
    if v < q1: return "Low"
    if v < q2: return "Medium"
    return "High"

seg["cls_relative"] = score.apply(rel_class)

print("\n=== Relative class counts ===")
print(seg["cls_relative"].value_counts().reindex(["Low","Medium","High"]).to_string())

print("\n=== Relative class by place ===")
print(pd.crosstab(seg["place"], seg["cls_relative"])
      .reindex(columns=["Low","Medium","High"], fill_value=0).to_string())

print("\n=== Absolute vs Relative side by side (mean CVI + classes by place) ===")
tab = seg.groupby("place").agg(
    mean_cvi=("cvi_W1_baseline","mean"),
    n=("frontageid","count")).round(2)
print(tab.sort_values("mean_cvi", ascending=False).to_string())

seg.to_file(os.path.join(OUT, "segments_final.gpkg"), driver="GPKG")
keep = ["frontageid","place","def_type","retreat_m_yr","mean_elev","mean_slope","lex_d",
        "r_geol","r_retreat","r_elev","r_slope",
        "cvi_W1_baseline","cls_W1_baseline","cls_relative"]
seg[keep].to_csv(os.path.join(OUT, "segments_final.csv"), index=False)
print("\nSaved: segments_final.gpkg + .csv")
