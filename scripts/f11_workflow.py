import os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
FIG=os.path.expanduser("~/suffolk_cvi/outputs/ch4_figs")
plt.rcParams.update({"font.family":"DejaVu Sans"})
fig,ax=plt.subplots(figsize=(8,10)); ax.set_xlim(0,10); ax.set_ylim(0,14); ax.axis("off")
def box(x,y,w,h,txt,fc="0.95"):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.1",
                 fc=fc,ec="black",lw=1.2))
    ax.text(x+w/2,y+h/2,txt,ha="center",va="center",fontsize=8.5)
def arr(x1,y1,x2,y2):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",
                 mutation_scale=14,lw=1.1,color="black"))
box(1,12.4,8,1.0,"OPEN DATA: NCERM 2024 (EA) | OS Terrain 50 | BGS 625k geology",fc="0.88")
box(1,10.8,8,0.9,"Harmonise to EPSG:27700 | clip to Benacre\u2013Thorpeness (33 frontages)")
box(1,9.2,8,0.9,"Derive indicators: retreat, elevation, slope, geomorphology")
box(1,7.6,8,0.9,"Normalise each indicator to 1\u20133 (low\u2013high vulnerability)")
box(0.5,6.0,4.3,0.9,"Weighted overlay\n(W1/W2/W3 scenarios)")
box(5.2,6.0,4.3,0.9,"Random Forest audit\n(learned importance)")
box(1,4.4,8,0.9,"Classify: absolute + relative (Low / Medium / High)")
box(1,2.8,8,0.9,"Validate vs Brooks & Spencer (2010) DSAS rates")
box(1,1.2,8,0.9,"Vulnerability maps + findings",fc="0.8")
arr(5,12.4,5,11.7); arr(5,10.8,5,10.1); arr(5,9.2,5,8.5); arr(5,7.6,5,6.9)
arr(3.5,6.0,3.5,5.3); arr(6.5,6.0,6.5,5.3)
arr(5,4.4,5,3.7); arr(5,2.8,5,2.1)
ax.text(5,13.7,"Figure 11. Open-data vulnerability workflow (GIS + machine learning)",
        ha="center",fontsize=10,fontweight="bold")
plt.tight_layout(); out=os.path.join(FIG,"fig_11_workflow.png"); plt.savefig(out,dpi=200,bbox_inches="tight"); print("Saved:",out)
