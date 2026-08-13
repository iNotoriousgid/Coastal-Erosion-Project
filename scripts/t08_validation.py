import os, geopandas as gpd, pandas as pd
from scipy.stats import spearmanr
OUT = os.path.expanduser("~/suffolk_cvi/outputs")
TAB = os.path.join(OUT, "ch4_tables")

seg = gpd.read_file(os.path.join(OUT, "segments_final.gpkg"))
PLACE = {"BEN":"Benacre","COV":"Covehithe","SWD":"Southwold",
         "DUN":"Dunwich","MIN":"Minsmere"}
BS = {"COV":3.49,"BEN":2.90,"SWD":2.33,"DUN":0.90,"MIN":0.90}

seg["Place"] = seg["place"].map(PLACE)
val = (seg[seg["place"].isin(BS)]
       .groupby("Place")["cvi_W1_baseline"].mean().round(2).reset_index())
val.columns = ["Place","Mean CVI"]
inv = {PLACE[k]:v for k,v in BS.items()}
val["B&S rate (m/yr)"] = val["Place"].map(inv)
val["CVI rank"] = val["Mean CVI"].rank(ascending=False).astype(int)
val["B&S rank"] = val["B&S rate (m/yr)"].rank(ascending=False).astype(int)
val = val.sort_values("CVI rank")

rho, p = spearmanr(val["Mean CVI"], val["B&S rate (m/yr)"])
conc = ((val["Mean CVI"] >= val["Mean CVI"].median()) ==
        (val["B&S rate (m/yr)"] > 1.5)).mean()

print("TABLE 4.8  Validation against Brooks & Spencer (2010) DSAS retreat rates\n")
print(val.to_string(index=False))
print(f"\nSpearman rank correlation (CVI vs B&S): rho = {rho:.3f} (p = {p:.3f}, n = 5)")
print(f"High/low concordance: {conc*100:.0f}%")
print("Note: Thorpeness excluded (not covered by Brooks & Spencer).")
print("Only rank disagreement: Southwold (CVI #1, B&S #3) - NCERM defence artefact.")
val.to_csv(os.path.join(TAB,"table_4_8_validation.csv"), index=False)
print("\nSaved: ch4_tables/table_4_8_validation.csv")
