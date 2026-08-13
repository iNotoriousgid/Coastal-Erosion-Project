import os
import geopandas as gpd
import pandas as pd

OUT  = os.path.expanduser("~/suffolk_cvi/outputs")
DATA = os.path.expanduser("~/suffolk_cvi/data")

seg = gpd.read_file(os.path.join(OUT, "segments_indicators.gpkg"))
geo = gpd.read_file(os.path.join(DATA, "geology_superficial.geojson")).to_crs(seg.crs)

HIGH = {"SAGR"}
MED  = {"DMTN", "CLSS"}
def rank_rock(code):
    if code in HIGH: return 3
    if code in MED:  return 2
    return 1

missing = seg[seg["rock"].isna()].copy()
print("Filling", len(missing), "frontages via nearest geology polygon:")

# nearest-neighbour join on segment centroids
miss_pts = missing.copy()
miss_pts["geometry"] = miss_pts.geometry.centroid
near = gpd.sjoin_nearest(miss_pts[["frontageid","geometry"]],
                         geo[["rock","lex_d","geometry"]],
                         how="left", distance_col="dist_m")

for _, r in near.iterrows():
    seg.loc[seg["frontageid"]==r["frontageid"], "rock"]  = r["rock"]
    seg.loc[seg["frontageid"]==r["frontageid"], "lex_d"] = r["lex_d"]
    print(f"  {r['frontageid']}: {r['lex_d']}  (nearest {r['dist_m']:.0f} m)")

seg["r_geol"] = seg["rock"].apply(rank_rock)

print("\nMissing geology now:", seg["rock"].isna().sum())
print("\nFinal geology rank distribution:")
print(seg["r_geol"].value_counts().sort_index().to_string())
print("\nFull indicator table check (missing per column):")
for c in ["retreat_m_yr","mean_elev","mean_slope","r_geol"]:
    print(f"  {c}: {seg[c].isna().sum()} missing")

seg.to_file(os.path.join(OUT, "segments_indicators.gpkg"), driver="GPKG")
cols = ["frontageid","place","def_type","retreat_m_yr","mean_elev","mean_slope","lex_d","rock","r_geol"]
seg[cols].to_csv(os.path.join(OUT, "segments_indicators.csv"), index=False)
print("\nUpdated: segments_indicators.gpkg + .csv")
