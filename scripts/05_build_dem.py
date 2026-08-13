import os, glob, zipfile, tempfile
import numpy as np
import rasterio
from rasterio.merge import merge

T50 = os.path.expanduser("~/suffolk_cvi/data/terrain50/terr50_gagg_gb/data/tm")
OUT = os.path.expanduser("~/suffolk_cvi/data/terrain50")

# CORRECTED coastal tiles: the coast falls in the 4x column at the south,
# 5x column at the north. tm55/tm56 don't exist (all sea).
WANT = ["tm45", "tm46", "tm47", "tm48", "tm57", "tm58"]

tmp = tempfile.mkdtemp()
asc_files = []
for code in WANT:
    zips = glob.glob(os.path.join(T50, f"{code}_*.zip"))
    if not zips:
        print(f"  [missing] {code}"); continue
    with zipfile.ZipFile(zips[0]) as z:
        for name in z.namelist():
            if name.lower().endswith(".asc"):
                z.extract(name, tmp)
                asc_files.append(os.path.join(tmp, name))
    print(f"  [ok] {code} -> extracted")

print(f"\n{len(asc_files)} ASC grids extracted. Mosaicking ...")

srcs = [rasterio.open(f) for f in asc_files]
mosaic, transform = merge(srcs)
src_nodata = srcs[0].nodata
for s in srcs: s.close()

z = mosaic[0].astype("float32")
# mask OS Terrain 50 nodata (usually -9999) so sea doesn't skew stats
nd = src_nodata if src_nodata is not None else -9999.0
z = np.where(z <= nd + 1, np.nan, z)

meta = dict(driver="GTiff", height=z.shape[0], width=z.shape[1],
            transform=transform, crs="EPSG:27700", count=1,
            dtype="float32", nodata=np.nan)

dem_path = os.path.join(OUT, "dem_frontage.tif")
with rasterio.open(dem_path, "w", **meta) as dst:
    dst.write(z, 1)

# slope (degrees) from 50 m posts
px = transform.a
py = -transform.e
gy, gx = np.gradient(np.nan_to_num(z, nan=0.0), py, px)
slope = np.degrees(np.arctan(np.sqrt(gx**2 + gy**2)))
slope = np.where(np.isnan(z), np.nan, slope)

slope_path = os.path.join(OUT, "slope_frontage.tif")
with rasterio.open(slope_path, "w", **meta) as dst:
    dst.write(slope.astype("float32"), 1)

print(f"\nSaved DEM  : {dem_path}")
print(f"Saved slope: {slope_path}")
with rasterio.open(dem_path) as d:
    print(f"  DEM size {d.width} x {d.height} | bounds {tuple(round(b) for b in d.bounds)}")
    v = d.read(1); v = v[np.isfinite(v)]
    print(f"  elev  min/mean/max: {v.min():.1f} / {v.mean():.1f} / {v.max():.1f} m")
sv = slope[np.isfinite(slope)]
print(f"  slope min/mean/max: {sv.min():.1f} / {sv.mean():.1f} / {sv.max():.1f} deg")
