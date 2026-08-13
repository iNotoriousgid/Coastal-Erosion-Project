import os, geopandas as gpd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.expanduser("~/suffolk_cvi/outputs"); FIG = os.path.join(OUT,"ch4_figs")
seg = gpd.read_file(os.path.join(OUT,"segments_final.gpkg"))
rp = seg.geometry.representative_point(); seg["northing"] = rp.y
PLACE={"BEN":"Benacre","COV":"Covehithe","SWD":"Southwold","DUN":"Dunwich","MIN":"Minsmere","ALB":"Thorpeness"}
seg["Place"]=seg["place"].map(PLACE)
seg=seg.sort_values("northing",ascending=False).reset_index(drop=True); seg["x"]=range(len(seg))
ORDER=["Benacre","Covehithe","Southwold","Dunwich","Minsmere","Thorpeness"]
markers={"Benacre":"o","Covehithe":"s","Southwold":"^","Dunwich":"D","Minsmere":"v","Thorpeness":"P"}
greys={"Benacre":"0.0","Covehithe":"0.3","Southwold":"0.55","Dunwich":"0.75","Minsmere":"0.9","Thorpeness":"1.0"}
plt.rcParams.update({"font.family":"DejaVu Sans"})
fig,ax=plt.subplots(figsize=(10,5))
ax.plot(seg["x"],seg["mean_slope"],color="black",lw=0.8,alpha=0.5,zorder=2)
for pl in ORDER:
    g=seg[seg["Place"]==pl]
    ax.scatter(g["x"],g["mean_slope"],label=pl,marker=markers[pl],facecolor=greys[pl],
               edgecolor="black",s=60,linewidth=0.8,zorder=3)
ax.axhline(5,ls="--",c="black",lw=1); ax.axhline(2,ls=":",c="black",lw=1)
ax.text(len(seg)-0.5,5.1,"Low vuln (>5\u00b0)",ha="right",va="bottom",fontsize=8)
ax.text(len(seg)-0.5,2.1,"Med (2-5\u00b0)",ha="right",va="bottom",fontsize=8)
ax.set_xlabel("Frontage (north \u2192 south)"); ax.set_ylabel("Mean slope (degrees)")
ax.set_title("Figure 3. Coastal slope profile, Benacre to Thorpeness")
ax.legend(title="Place",fontsize=8,ncol=2,frameon=True,edgecolor="black")
ax.grid(True,axis="y",color="0.85",lw=0.5)
for s in ["top","right"]: ax.spines[s].set_visible(False)
plt.tight_layout(); out=os.path.join(FIG,"fig_03_slope_profile.png"); plt.savefig(out,dpi=200); print("Saved:",out)
