import os, requests, time
import numpy as np
import rasterio
from rasterio.merge import merge

OUT = os.path.expanduser("~/suffolk_cvi/data/lidar")
TILES = os.path.join(OUT, "tiles")
os.makedirs(TILES, exist_ok=True)

# full study bbox (EPSG:27700), padded
XMIN, YMIN, XMAX, YMAX = 628000, 258000, 656000, 287000
RES  = 5      # metres/pixel
STEP = 4000   # tile size in metres (4 km chunks -> safe request size)

base = ("https://environment.data.gov.uk/image/rest/services/"
        "SURVEY/LIDARCompositeDTM1m2022/MapServer/exportImage")

def fetch(x0, y0, x1, y1, path):
    w = int((x1 - x0) / RES)
    h = int((y1 - y0) / RES)
    params = {
        "bbox": f"{x0},{y0},{x1},{y1}",
        "bboxSR": 27700, "imageSR": 27700,
        "size": f"{w},{h}",
        "format": "tiff", "pixelType": "F32",
        "noData": -9999,
        "interpolation": "RSP_BilinearInterpolation",
        "f": "image",
    }
    r = requests.get(base, params=params, timeout=300)
    ct = r.headers.get("content-type", "")
    if r.status_code == 200 and "image" in ct:
        with open(path, "wb") as f:
            f.write(r.content)
        return True, f"{os.path.getsize(path)/1e6:.1f} MB"
    return False, f"HTTP {r.status_code} {ct} {r.text[:120]}"

xs = list(range(XMIN, XMAX, STEP))
ys = list(range(YMIN, YMAX, STEP))
print(f"Grid: {len(xs)} x {len(ys)} = {len(xs)*len(ys)} tiles of {STEP} m @ {RES} m/px\n")

saved = []
for i, x0 in enumerate(xs):
    for j, y0 in enumerate(ys):
        x1 = min(x0 + STEP, XMAX)
        y1 = min(y0 + STEP, YMAX)
        p = os.path.join(TILES, f"t_{x0}_{y0}.tif")
        if os.path.exists(p) and os.path.getsize(p) > 1000:
            saved.append(p); print(f"  [skip] {os.path.basename(p)} exists"); continue
        ok, msg = fetch(x0, y0, x1, y1, p)
        print(f"  [{'OK ' if ok else 'FAIL'}] {os.path.basename(p)}  {msg}")
        if ok: saved.append(p)
        time.sleep(0.5)

print(f"\nFetched {len(saved)} tiles. Merging ...")
srcs = [rasterio.open(p) for p in saved]
mosaic, transform = merge(srcs)
meta = srcs[0].meta.copy()
meta.update(height=mosaic.shape[1], width=mosaic.shape[2],
            transform=transform, count=1, dtype="float32", nodata=-9999)
out_path = os.path.join(OUT, "dtm_frontage_5m.tif")
with rasterio.open(out_path, "w", **meta) as dst:
    dst.write(mosaic[0].astype("float32"), 1)
for s in srcs: s.close()

with rasterio.open(out_path) as d:
    b = d.read(1); v = b[b > -9999]
    print(f"\nSaved mosaic: {out_path}")
    print(f"  size {d.width} x {d.height} | CRS {d.crs}")
    print(f"  elev min/mean/max: {v.min():.1f} / {v.mean():.1f} / {v.max():.1f} m")
