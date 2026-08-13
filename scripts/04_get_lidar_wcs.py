import os, requests

OUT = os.path.expanduser("~/suffolk_cvi/data/lidar")
os.makedirs(OUT, exist_ok=True)

# study-frontage bbox in EPSG:27700 (from NCERM run), padded slightly
XMIN, YMIN, XMAX, YMAX = 628000, 258000, 656000, 287000
RES = 5  # metres per pixel -> analysis grid resolution

width  = (XMAX - XMIN) // RES
height = (YMAX - YMIN) // RES
print(f"Requesting {width} x {height} px at {RES} m over bbox "
      f"{XMIN},{YMIN},{XMAX},{YMAX}")

base = ("https://environment.data.gov.uk/image/rest/services/"
        "SURVEY/LIDARCompositeDTM1m2022/MapServer/exportImage")
params = {
    "bbox": f"{XMIN},{YMIN},{XMAX},{YMAX}",
    "bboxSR": 27700,
    "imageSR": 27700,
    "size": f"{width},{height}",
    "format": "tiff",
    "pixelType": "F32",
    "noData": -9999,
    "interpolation": "RSP_BilinearInterpolation",
    "f": "image",
}

out_path = os.path.join(OUT, "dtm_frontage_5m.tif")
print("Downloading from ESRI REST ImageServer ...")
r = requests.get(base, params=params, timeout=300, stream=True)
print("HTTP", r.status_code, "| content-type:", r.headers.get("content-type"))

if r.status_code == 200 and "image" in r.headers.get("content-type", ""):
    with open(out_path, "wb") as f:
        for chunk in r.iter_content(1 << 16):
            f.write(chunk)
    mb = os.path.getsize(out_path) / 1e6
    print(f"Saved: {out_path}  ({mb:.1f} MB)")
else:
    print("Did NOT get an image back. First 500 chars of response:")
    print(r.text[:500])
