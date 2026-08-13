import os
import numpy as np
import geopandas as gpd
import pandas as pd
import rasterio
from rasterstats import zonal_stats

OUT = os.path.expanduser("~/suffolk_cvi/outputs")
T50 = os.path.expanduser("~/suffolk_cvi/data/terrain50")

frontage = gpd.read_file(os.path.join(OUT, "study_frontage.gpkg"))
print("Frontages:", len(frontage), "| CRS:", frontage.crs)

# frontage polygons are thin coastal slivers; buffer landward a little so the
# 50 m DEM has cells to sample (use a 100 m buffer around each frontage)
buff = frontage.copy()
buff["geometry"] = buff.geometry.buffer(100)

dem_path   = os.path.join(T50, "dem_frontage.tif")
slope_path = os.path.join(T50, "slope_frontage.tif")

def zonal_mean(vector, raster, name):
    stats = zonal_stats(vector, raster, stats=["mean"], nodata=np.nan,
                        all_touched=True)
    return [s["mean"] for s in stats]

print("Computing zonal statistics (elevation, slope) ...")
frontage["mean_elev"]  = zonal_mean(buff, dem_path,   "elev")
frontage["mean_slope"] = zonal_mean(buff, slope_path, "slope")

# retreat rate already present as retreat_m_yr
tbl = frontage[["frontageid", "place", "def_type",
                "retreat_m_yr", "mean_elev", "mean_slope"]].copy()

print("\nSegment table (first 12 rows):")
pd.set_option("display.width", 200)
print(tbl.head(12).round(2).to_string(index=False))

print("\nBy place (means):")
print(frontage.groupby("place")[["retreat_m_yr","mean_elev","mean_slope"]]
      .mean().round(2).to_string())

print("\nMissing values per column:")
print(tbl.isna().sum().to_string())

frontage.to_file(os.path.join(OUT, "segments_indicators.gpkg"), driver="GPKG")
tbl.to_csv(os.path.join(OUT, "segments_indicators.csv"), index=False)
print("\nSaved: segments_indicators.gpkg + .csv")
