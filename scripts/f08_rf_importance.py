import os, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
OUT=os.path.expanduser("~/suffolk_cvi/outputs"); FIG=os.path.join(OUT,"ch4_figs")
imp=pd.read_csv(os.path.join(OUT,"rf_importance.csv"),index_col=0).iloc[:,0]
NAME={"r_geol":"Geomorphology","r_retreat":"Retreat rate","r_elev":"Elevation","r_slope":"Slope"}
W1={"r_geol":0.30,"r_retreat":0.30,"r_elev":0.24,"r_slope":0.16}
imp=imp.sort_values()
labels=[NAME[k] for k in imp.index]
import numpy as np
y=np.arange(len(imp)); h=0.38
plt.rcParams.update({"font.family":"DejaVu Sans"})
fig,ax=plt.subplots(figsize=(9,5))
ax.barh(y+h/2,imp.values,h,label="RF importance",color="0.2",edgecolor="black",linewidth=0.7)
ax.barh(y-h/2,[W1[k] for k in imp.index],h,label="Expert weight (W1)",
        color="0.8",edgecolor="black",linewidth=0.7,hatch="///")
ax.set_yticks(y); ax.set_yticklabels(labels)
ax.set_xlabel("Importance / weight")
ax.set_title("Figure 8. Random Forest feature importance vs expert weighting")
ax.legend(fontsize=8,frameon=True,edgecolor="black",loc="lower right")
for s in ["top","right"]: ax.spines[s].set_visible(False)
plt.tight_layout(); out=os.path.join(FIG,"fig_08_rf_importance.png"); plt.savefig(out,dpi=200); print("Saved:",out)
