import os
import geopandas as gpd
import pandas as pd

DATA = os.path.expanduser("~/suffolk_cvi/data/ncerm2024.gpkg")
gdf = gpd.read_file(DATA, layer="NCERM_NFI_2105_0CC")

smp7 = gdf[gdf["smp_no"] == 7].copy()
print("SMP7 (Lowestoft to Felixstowe) frontages:", len(smp7))

# representative point (on the polygon) gives a stable easting/northing per frontage
rep = smp7.geometry.representative_point()
smp7["easting"]  = rep.x.round(0).astype(int)
smp7["northing"] = rep.y.round(0).astype(int)

cols = ["frontageid", "smp_pu", "def_type", "nfi2105_0", "easting", "northing"]
out = smp7[cols].sort_values("northing", ascending=False).reset_index(drop=True)

pd.set_option("display.max_rows", None)
pd.set_option("display.width", 200)
print("\nFrontages sorted NORTH -> SOUTH (Benacre is near the top, Thorpeness lower down):\n")
print(out.to_string(index=False))

print("\nNorthing range:", out["northing"].min(), "to", out["northing"].max())
