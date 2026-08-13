import os, geopandas as gpd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
OUT=os.path.expanduser("~/suffolk_cvi/outputs"); FIG=os.path.join(OUT,"ch4_figs")
seg=gpd.read_file(os.path.join(OUT,"segments_final.gpkg"))
seg["cx"]=seg.geometry.centroid.x; seg["cy"]=seg.geometry.centroid.y
disp=seg.copy(); disp["geometry"]=disp.geometry.buffer(300)
plt.rcParams.update({"font.family":"DejaVu Sans"})
fig,ax=plt.subplots(figsize=(7,9))
disp.plot(ax=ax,facecolor="0.3",edgecolor="black",linewidth=0.4)
PLACE={"BEN":"Benacre","COV":"Covehithe","SWD":"Southwold","DUN":"Dunwich","MIN":"Minsmere","ALB":"Thorpeness"}
seen=set()
for _,r in seg.sort_values("cy",ascending=False).iterrows():
    p=PLACE.get(r["place"])
    if p and p not in seen:
        ax.annotate(p,(r["cx"],r["cy"]),xytext=(r["cx"]+1800,r["cy"]),fontsize=9,va="center",
                    arrowprops=dict(arrowstyle="-",lw=0.6)); seen.add(p)
# north arrow + extent note
ax.annotate("N",xy=(0.92,0.95),xytext=(0.92,0.86),xycoords="axes fraction",
            ha="center",fontsize=12,fontweight="bold",
            arrowprops=dict(arrowstyle="-|>",color="black"))
ax.text(0.02,0.02,"SMP7: Lowestoft to Felixstowe\nStudy frontage, EPSG:27700",
        transform=ax.transAxes,fontsize=8,va="bottom")
ax.set_title("Figure 10. Study area: the east Suffolk coast,\nBenacre to Thorpeness")
ax.set_xlabel("Easting (m)"); ax.set_ylabel("Northing (m)"); ax.set_aspect("equal")
for s in ["top","right"]: ax.spines[s].set_visible(False)
plt.tight_layout(); out=os.path.join(FIG,"fig_10_study_area.png"); plt.savefig(out,dpi=200); print("Saved:",out)
