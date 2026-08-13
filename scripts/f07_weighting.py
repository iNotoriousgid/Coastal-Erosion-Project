import os, geopandas as gpd, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
OUT=os.path.expanduser("~/suffolk_cvi/outputs"); FIG=os.path.join(OUT,"ch4_figs")
seg=gpd.read_file(os.path.join(OUT,"segments_final.gpkg"))
order=["Low","Medium","High"]
def cnt(c): return [ (seg[c]==k).sum() for k in order ]
data={"W1 Baseline":cnt("cls_W1_baseline"),"W2 Equal":cnt("cls_W2_equal"),
      "W3 Geology-emph":cnt("cls_W3_physical_geol"),"Relative":cnt("cls_relative")}
x=np.arange(len(order)); w=0.2
greys=["0.1","0.4","0.65","0.85"]; hatch=["","///","xxx","..."]
plt.rcParams.update({"font.family":"DejaVu Sans"})
fig,ax=plt.subplots(figsize=(9,5))
for i,(k,v) in enumerate(data.items()):
    ax.bar(x+(i-1.5)*w,v,w,label=k,color=greys[i],edgecolor="black",
           linewidth=0.7,hatch=hatch[i])
ax.set_xticks(x); ax.set_xticklabels(order)
ax.set_ylabel("Number of frontages")
ax.set_title("Figure 7. Vulnerability class counts across weighting scenarios")
ax.legend(fontsize=8,frameon=True,edgecolor="black")
for s in ["top","right"]: ax.spines[s].set_visible(False)
plt.tight_layout(); out=os.path.join(FIG,"fig_07_weighting.png"); plt.savefig(out,dpi=200); print("Saved:",out)
