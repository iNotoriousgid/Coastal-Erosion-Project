import os
import geopandas as gpd
import pandas as pd

DATA = os.path.expanduser("~/suffolk_cvi/data/ncerm2024.gpkg")
OUT  = os.path.expanduser("~/suffolk_cvi/outputs")
os.makedirs(OUT, exist_ok=True)

# study frontage: Benacre (BEN 6.1) in north -> Thorpeness (ALB 14.1) in south
NORTH_FID = 25060   # BEN 6.1
SOUTH_FID = 25970   # ALB 14.1 (Thorpeness)

gdf = gpd.read_file(DATA, layer="NCERM_NFI_2105_0CC")
smp7 = gdf[gdf["smp_no"] == 7].copy()

# northings of the two anchor frontages define the study band
rp = smp7.geometry.representative_point()
smp7["northing"] = rp.y
n_north = smp7.loc[smp7["frontageid"] == NORTH_FID, "northing"].iloc[0]
n_south = smp7.loc[smp7["frontageid"] == SOUTH_FID, "northing"].iloc[0]
print(f"North anchor (BEN 6.1) northing: {n_north:.0f}")
print(f"South anchor (Thorpeness) northing: {n_south:.0f}")

study = smp7[(smp7["northing"] <= n_north) & (smp7["northing"] >= n_south)].copy()
study = study.sort_values("northing", ascending=False).reset_index(drop=True)

# derive annual retreat rate: cumulative distance to 2105 over 100-year base
study["retreat_m_yr"] = study["nfi2105_0"] / 100.0

# tidy place label from the policy-unit prefix (BEN/COV/SWD/DUN/MIN/ALB)
study["place"] = study["smp_pu"].str.split().str[0]

keep = ["frontageid", "smp_pu", "place", "def_type",
        "nfi2105_0", "retreat_m_yr", "geometry"]
study = study[keep]

print("\nStudy frontage: Benacre -> Thorpeness")
print("Frontages in study area:", len(study))
print("\nRetreat rate summary (m/yr):")
print(study["retreat_m_yr"].describe().round(3).to_string())

print("\nBy place (mean retreat m/yr, count):")
print(study.groupby("place")["retreat_m_yr"]
          .agg(["mean", "count"]).round(3).to_string())

out_path = os.path.join(OUT, "study_frontage.gpkg")
study.to_file(out_path, driver="GPKG")
print("\nSaved:", out_path)
