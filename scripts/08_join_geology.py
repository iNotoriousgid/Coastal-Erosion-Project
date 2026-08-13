import os
import geopandas as gpd
import pandas as pd

OUT  = os.path.expanduser("~/suffolk_cvi/outputs")
DATA = os.path.expanduser("~/suffolk_cvi/data")

seg = gpd.read_file(os.path.join(OUT, "segments_indicators.gpkg"))
geo = gpd.read_file(os.path.join(DATA, "geology_superficial.geojson")).to_crs(seg.crs)
print("Segments:", len(seg), "| geology polygons:", len(geo))

# erosion-vulnerability rank by simplified rock code / lexicon
HIGH = {"SAGR"}                    # sand & gravel (incl. Crag, glacial, raised marine)
MED  = {"DMTN", "CLSS"}            # till (diamicton), alluvium (clay-silt-sand)

def rank_rock(code):
    if code in HIGH: return 3
    if code in MED:  return 2
    return 1

# buffer segments landward so thin frontage slivers capture a geology polygon
seg_buf = seg.copy()
seg_buf["geometry"] = seg_buf.geometry.buffer(150)

# dominant geology per segment by largest overlap area
joined = gpd.overlay(seg_buf[["frontageid", "geometry"]], 
                     geo[["rock", "lex_d", "geometry"]], how="intersection")
joined["area"] = joined.geometry.area
dom = (joined.sort_values("area")
             .groupby("frontageid")
             .tail(1)[["frontageid", "rock", "lex_d"]])

seg = seg.merge(dom, on="frontageid", how="left")
seg["r_geol"] = seg["rock"].apply(rank_rock)

print("\nGeology assigned per segment (by place):")
print(seg.groupby(["place", "lex_d"]).size().to_string())

print("\nGeology rank distribution:")
print(seg["r_geol"].value_counts().sort_index().to_string())

print("\nMissing geology:", seg["rock"].isna().sum())

seg.to_file(os.path.join(OUT, "segments_indicators.gpkg"), driver="GPKG")
cols = ["frontageid","place","def_type","retreat_m_yr","mean_elev","mean_slope","lex_d","rock","r_geol"]
seg[cols].to_csv(os.path.join(OUT, "segments_indicators.csv"), index=False)
print("\nUpdated: segments_indicators.gpkg + .csv")
