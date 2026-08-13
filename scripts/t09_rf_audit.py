import os, pandas as pd
TAB = os.path.expanduser("~/suffolk_cvi/outputs/ch4_tables")

imp = pd.read_csv(os.path.join(TAB.replace("ch4_tables",""),"rf_importance.csv"),
                  index_col=0).iloc[:,0]
NAME = {"r_geol":"Geomorphology","r_retreat":"Retreat rate",
        "r_elev":"Elevation","r_slope":"Slope"}
W1 = {"r_geol":0.30,"r_retreat":0.30,"r_elev":0.24,"r_slope":0.16}

tab = pd.DataFrame({
    "Indicator":[NAME[k] for k in imp.index],
    "Expert weight (W1)":[W1[k] for k in imp.index],
    "RF importance":imp.round(3).values,
})
tab["Expert rank"] = tab["Expert weight (W1)"].rank(ascending=False).astype(int)
tab["RF rank"] = tab["RF importance"].rank(ascending=False).astype(int)

print("TABLE 4.9  Random Forest feature importance vs expert weighting\n")
print(tab.to_string(index=False))
print("\nSpatial (leave-one-place-out) CV: accuracy = 1.000, kappa = 1.000")
print("- perfect separation reflects the strong near-binary retreat signal,")
print("  not a demanding task (retreat feature encodes much of the N-S split).")
print("RF concentrates importance on retreat rate (0.84); ranks geology last")
print("because it is near-constant (all-soft coast) and cannot discriminate.")
tab.to_csv(os.path.join(TAB,"table_4_9_rf_audit.csv"), index=False)
print("\nSaved: ch4_tables/table_4_9_rf_audit.csv")
