import os, geopandas as gpd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

OUT = os.path.expanduser("~/suffolk_cvi/outputs"); FIG = os.path.join(OUT,"ch4_figs")
seg = gpd.read_file(os.path.join(OUT,"segments_final.gpkg"))
seg["cx"] = seg.geometry.centroid.x
seg["cy"] = seg.geometry.centroid.y

disp = seg.copy()
disp["geometry"] = disp.geometry.buffer(250)

STYLE = {"Low":   dict(fc="0.9", hatch=""),
         "Medium":dict(fc="0.55",hatch="///"),
         "High":  dict(fc="0.15",hatch="xxx")}

plt.rcParams.update({"font.family":"DejaVu Sans"})
fig, ax = plt.subplots(figsize=(7,9))
for cls,st in STYLE.items():
    sub = disp[disp["cls_relative"]==cls]
    if len(sub):
        sub.plot(ax=ax, facecolor=st["fc"], edgecolor="black",
                 linewidth=0.5, hatch=st["hatch"])

PLACE={"BEN":"Benacre","COV":"Covehithe","SWD":"Southwold","DUN":"Dunwich","MIN":"Minsmere","ALB":"Thorpeness"}
seen=set()
for _,r in seg.sort_values("cy", ascending=False).iterrows():
    p=PLACE.get(r["place"])
    if p and p not in seen:
        ax.annotate(p,(r["cx"],r["cy"]),xytext=(r["cx"]+1500,r["cy"]),fontsize=8,
                    va="center",arrowprops=dict(arrowstyle="-",lw=0.5))
        seen.add(p)

leg=[Patch(facecolor=STYLE[c]["fc"],edgecolor="black",hatch=STYLE[c]["hatch"],label=c)
     for c in ["Low","Medium","High"]]
ax.legend(handles=leg,title="Relative vulnerability",loc="lower left",
          fontsize=9,frameon=True,edgecolor="black")
ax.set_title("Figure 5. Relative coastal erosion vulnerability,\nBenacre to Thorpeness")
ax.set_xlabel("Easting (m)"); ax.set_ylabel("Northing (m)")
ax.set_aspect("equal")
for s in ["top","right"]: ax.spines[s].set_visible(False)
plt.tight_layout(); out=os.path.join(FIG,"fig_05_cvi_map.png"); plt.savefig(out,dpi=200); print("Saved:",out)
