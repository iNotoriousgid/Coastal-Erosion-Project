import os, geopandas as gpd, pandas as pd
OUT = os.path.expanduser("~/suffolk_cvi/outputs")
TAB = os.path.join(OUT, "ch4_tables")

seg = gpd.read_file(os.path.join(OUT, "segments_final.gpkg"))
order = ["Low","Medium","High"]

def counts(col):
    return seg[col].value_counts().reindex(order, fill_value=0)

tab = pd.DataFrame({
    "W1 Baseline (absolute)":   counts("cls_W1_baseline"),
    "W2 Equal (absolute)":      counts("cls_W2_equal"),
    "W3 Geology-emph (absolute)":counts("cls_W3_physical_geol"),
    "Relative (quantile)":      counts("cls_relative"),
})
tab.index.name = "Class"
tab = tab.reset_index()

print("TABLE 4.6  Vulnerability class counts (n = 33 frontages)\n")
print(tab.to_string(index=False))
print("\nAbsolute schemes: whole coast classes Medium-High (no Low) - reflects")
print("uniformly soft frontage. Relative scheme discriminates within the coast.")
tab.to_csv(os.path.join(TAB,"table_4_6_classification.csv"), index=False)
print("\nSaved: ch4_tables/table_4_6_classification.csv")
