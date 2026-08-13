import os
import geopandas as gpd
import pandas as pd

DATA = os.path.expanduser("~/suffolk_cvi/data/ncerm2024.gpkg")
OUT  = os.path.expanduser("~/suffolk_cvi/outputs")
os.makedirs(OUT, exist_ok=True)

MAIN_LAYER = "NCERM_NFI_2105_0CC"
RATE_COL   = "nfi2105_0"
YEARS      = 100  # 2005 base -> 2105

print("Reading:", MAIN_LAYER)
gdf = gpd.read_file(DATA, layer=MAIN_LAYER)
print("Total national frontages:", len(gdf), "| CRS:", gdf.crs)

# --- see which SMPs exist so we target the right one ---
print("\nUnique smp_name values containing 'Lowestoft' or 'Landguard':")
mask_name = gdf["smp_name"].str.contains("Lowestoft|Landguard|Suffolk", case=False, na=False)
print(gdf.loc[mask_name, ["smp_no", "smp_name"]].drop_duplicates().to_string(index=False))

print("\nAll SMP numbers/names present (for reference):")
print(gdf[["smp_no", "smp_name"]].drop_duplicates().sort_values("smp_no").to_string(index=False))
