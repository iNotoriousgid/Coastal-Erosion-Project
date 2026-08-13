import os
import pandas as pd
import geopandas as gpd

path = os.path.expanduser("~/suffolk_cvi/data/ncerm2024.gpkg")
print("FILE:", path, "\n")

try:
    import pyogrio
    layers = list(pyogrio.list_layers(path)[:, 0])
except Exception:
    import fiona
    layers = fiona.listlayers(path)

print("LAYERS:")
for l in layers:
    print("   -", l)
print()

for layer in layers:
    try:
        gdf = gpd.read_file(path, layer=layer, rows=200)
    except Exception as e:
        print(f"[could not read {layer}: {e}]\n")
        continue
    print("=" * 70)
    print("LAYER      :", layer)
    print("CRS        :", gdf.crs)
    print("GEOM TYPES :", gdf.geom_type.value_counts().to_dict())
    print("N (sampled):", len(gdf))
    print("COLUMNS:")
    for c in gdf.columns:
        print("   ", c, "|", str(gdf[c].dtype))
    print()

# full attribute dump of the richest layer (usually the erosion-risk zones)
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 220)
main = layers[0]
gdf = gpd.read_file(path, layer=main, rows=3)
print("=" * 70)
print("SAMPLE ROWS FROM:", main)
print(gdf.drop(columns=gdf.geometry.name).head(3).to_string())
