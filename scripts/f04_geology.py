import os, geopandas as gpd, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.expanduser("~/suffolk_cvi/outputs"); FIG = os.path.join(OUT,"ch4_figs")
seg = gpd.read_file(os.path.join(OUT,"segments_final.gpkg"))
PLACE={"BEN":"Benacre","COV":"Covehithe","SWD":"Southwold","DUN":"Dunwich","MIN":"Minsmere","ALB":"Thorpeness"}
seg["Place"]=seg["place"].map(PLACE)
ORDER=["Benacre","Covehithe","Southwold","Dunwich","Minsmere","Thorpeness"]

# shorten lithology labels
LITH={"GLACIAL SAND AND GRAVEL":"Sand & gravel","CRAG GROUP":"Crag Group",
      "ALLUVIUM":"Alluvium","TILL":"Till","RAISED MARINE DEPOSITS (UNDIFFERENTIATED)":"Raised marine"}
seg["Lith"]=seg["lex_d"].map(lambda v: LITH.get(v,v))

ct=pd.crosstab(seg["Place"],seg["Lith"]).reindex(ORDER).fillna(0)
liths=list(ct.columns)
greys=[str(round(g,2)) for g in [0.15,0.4,0.6,0.8,0.95][:len(liths)]]
hatches=["","///","...","xxx","\\\\"][:len(liths)]

plt.rcParams.update({"font.family":"DejaVu Sans"})
fig,ax=plt.subplots(figsize=(10,5))
left=pd.Series(0.0,index=ct.index)
for lith,gy,ht in zip(liths,greys,hatches):
    ax.barh(ct.index,ct[lith],left=left,label=lith,color=gy,
            edgecolor="black",linewidth=0.7,hatch=ht)
    left+=ct[lith]

ax.set_xlabel("Number of frontages")
ax.set_title("Figure 4. Superficial geology composition by place")
ax.legend(title="Superficial deposit",fontsize=8,frameon=True,edgecolor="black",
          loc="lower right")
ax.invert_yaxis()  # Benacre (north) at top
for s in ["top","right"]: ax.spines[s].set_visible(False)
plt.tight_layout(); out=os.path.join(FIG,"fig_04_geology.png"); plt.savefig(out,dpi=200); print("Saved:",out)
