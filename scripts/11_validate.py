import os
import numpy as np
import geopandas as gpd
import pandas as pd
from scipy.stats import spearmanr

OUT = os.path.expanduser("~/suffolk_cvi/outputs")
seg = gpd.read_file(os.path.join(OUT, "segments_final.gpkg"))

# --- published Brooks & Spencer (2010) long-term (1883-2008) rates, m/yr ---
# Covehithe ~3.49 ; Benacre/Southwold section 2.3-3.5 ; Dunwich-Minsmere ~0.9
# Thorpeness (ALB) not covered by B&S -> excluded from external validation
BS = {
    "COV": 3.49,
    "BEN": 2.90,   # within Benacre-Southwold 2.3-3.5 block
    "SWD": 2.33,   # Easton/Southwold ~2.33
    "DUN": 0.90,
    "MIN": 0.90,
}

place = seg.groupby("place").agg(
    cvi=("cvi_W1_baseline","mean"),
    n=("frontageid","count")).reset_index()
place["bs_rate"] = place["place"].map(BS)

val = place.dropna(subset=["bs_rate"]).copy()
print("Places used in external validation (B&S-covered):")
print(val[["place","n","cvi","bs_rate"]].round(2).to_string(index=False))

rho, p = spearmanr(val["cvi"], val["bs_rate"])
print(f"\nSpearman rank correlation (CVI vs B&S rate): rho = {rho:.3f}, p = {p:.3f}")

# rank comparison
val = val.sort_values("cvi", ascending=False).reset_index(drop=True)
val["rank_cvi"] = val["cvi"].rank(ascending=False).astype(int)
val["rank_bs"]  = val["bs_rate"].rank(ascending=False).astype(int)
print("\nRank agreement:")
print(val[["place","rank_cvi","rank_bs"]].to_string(index=False))

# concordance: does High CVI == High B&S retreat (>1.5 m/yr)?
val["cvi_high"] = val["cvi"] >= val["cvi"].median()
val["bs_high"]  = val["bs_rate"] > 1.5
agree = (val["cvi_high"] == val["bs_high"]).mean()
print(f"\nHigh/Low concordance: {agree*100:.0f}% of B&S-covered places agree")

print("\nNote: Thorpeness (ALB) excluded - not covered by Brooks & Spencer;")
print("its High-geology / Low-NCERM tension is discussed qualitatively.")
