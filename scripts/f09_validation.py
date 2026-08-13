import os, geopandas as gpd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
OUT=os.path.expanduser("~/suffolk_cvi/outputs"); FIG=os.path.join(OUT,"ch4_figs")
seg=gpd.read_file(os.path.join(OUT,"segments_final.gpkg"))
PLACE={"BEN":"Benacre","COV":"Covehithe","SWD":"Southwold","DUN":"Dunwich","MIN":"Minsmere"}
BS={"COV":3.49,"BEN":2.90,"SWD":2.33,"DUN":0.90,"MIN":0.90}
seg["Place"]=seg["place"].map(PLACE)
d=seg[seg["place"].isin(BS)].groupby("Place")["cvi_W1_baseline"].mean().reset_index()
inv={PLACE[k]:v for k,v in BS.items()}
d["bs"]=d["Place"].map(inv)
markers={"Benacre":"o","Covehithe":"s","Southwold":"^","Dunwich":"D","Minsmere":"v"}
greys={"Benacre":"0.0","Covehithe":"0.3","Southwold":"0.55","Dunwich":"0.75","Minsmere":"0.9"}
plt.rcParams.update({"font.family":"DejaVu Sans"})
fig,ax=plt.subplots(figsize=(7,6))
for _,r in d.iterrows():
    ax.scatter(r["bs"],r["cvi_W1_baseline"],marker=markers[r["Place"]],
               facecolor=greys[r["Place"]],edgecolor="black",s=110,linewidth=0.9,label=r["Place"])
    ax.annotate(r["Place"],(r["bs"],r["cvi_W1_baseline"]),xytext=(6,4),
                textcoords="offset points",fontsize=8)
ax.set_xlabel("Brooks & Spencer (2010) retreat rate (m yr$^{-1}$)")
ax.set_ylabel("Mean baseline CVI")
ax.set_title("Figure 9. Open-data CVI vs published field retreat rates\n(Spearman $\\rho$ = 0.667, 100% high/low concordance)")
ax.grid(True,color="0.9",lw=0.5)
for s in ["top","right"]: ax.spines[s].set_visible(False)
plt.tight_layout(); out=os.path.join(FIG,"fig_09_validation.png"); plt.savefig(out,dpi=200); print("Saved:",out)
