import os, pandas as pd
TAB = os.path.expanduser("~/suffolk_cvi/outputs/ch4_tables")

rows = [
    ["Geomorphology (geology)", 0.30, 0.25, 0.40],
    ["Retreat rate",           0.30, 0.25, 0.30],
    ["Elevation",              0.24, 0.25, 0.20],
    ["Slope",                  0.16, 0.25, 0.10],
]
cols = ["Indicator","W1: Baseline","W2: Equal","W3: Geology-emphasis"]
tab = pd.DataFrame(rows, columns=cols)

print("TABLE 4.5  Indicator weighting scenarios for sensitivity analysis\n")
print(tab.to_string(index=False))
print("\nW1 = physical primacy of geology and retreat; W2 = neutral control;")
print("W3 = geology up-weighted to test soft-material sensitivity.")
print("All scenarios sum to 1.00.")
tab.to_csv(os.path.join(TAB,"table_4_5_weights.csv"), index=False)
print("\nSaved: ch4_tables/table_4_5_weights.csv")
