import os, pandas as pd
TAB = os.path.expanduser("~/suffolk_cvi/outputs/ch4_tables")

rows = [
    ["Geomorphology (geology)","Consolidated bedrock (none present)",
     "Till / diamicton; alluvium","Sand & gravel, Crag, raised marine"],
    ["Retreat rate (m/yr)","< 0.5","0.5 - 2.0","> 2.0"],
    ["Elevation (m AOD)","> 10","5 - 10","< 5"],
    ["Slope (degrees)","> 5","2 - 5","< 2"],
]
cols = ["Indicator","Low (1)","Medium (2)","High (3)"]
tab = pd.DataFrame(rows, columns=cols)

pd.set_option("display.width", 200); pd.set_option("display.max_colwidth", 45)
print("TABLE 4.3  Indicator normalisation scheme (1 = low, 3 = high vulnerability)\n")
print(tab.to_string(index=False))
print("\nNote: lower elevation and gentler slope = higher vulnerability (low-lying,")
print("exposed). Geomorphology ranked by material cohesion / erodibility.")
tab.to_csv(os.path.join(TAB, "table_4_3_ranking.csv"), index=False)
print("\nSaved: ch4_tables/table_4_3_ranking.csv")
