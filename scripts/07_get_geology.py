import os, requests
import geopandas as gpd

OUT = os.path.expanduser("~/suffolk_cvi/outputs")
DATA = os.path.expanduser("~/suffolk_cvi/data")
os.makedirs(DATA, exist_ok=True)

# frontage bbox in WGS84 lon/lat (OGC API default CRS84)
# study area ~ lon 1.50-1.75 E, lat 52.10-52.40 N (Benacre->Thorpeness)
bbox = "1.45,52.08,1.80,52.42"  # minlon,minlat,maxlon,maxlat

base = "https://ogcapi.bgs.ac.uk/collections/bgsgeology625ksuperficial/items"
params = {"bbox": bbox, "limit": 1000, "f": "json"}

print("Requesting BGS 625k superficial over frontage bbox ...")
r = requests.get(base, params=params, timeout=120)
print("HTTP", r.status_code, "| content-type:", r.headers.get("content-type"))

if r.status_code != 200:
    print("Response head:", r.text[:400]); raise SystemExit

gj = r.json()
n = len(gj.get("features", []))
print("Features returned:", n)

path = os.path.join(DATA, "geology_superficial.geojson")
with open(path, "w") as f:
    f.write(r.text)

g = gpd.read_file(path)
print("CRS:", g.crs, "| features:", len(g))
print("\nColumns:", list(g.columns))

# find the lithology / description field
cand = [c for c in g.columns if any(k in c.lower()
        for k in ["lex","rcs","descr","lithol","rock","name"])]
print("\nLikely lithology columns:", cand)
for c in cand[:4]:
    print(f"\n-- {c} unique values --")
    print(g[c].value_counts().head(15).to_string())
