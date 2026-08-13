import os, pandas as pd
TAB = os.path.expanduser("~/suffolk_cvi/outputs/ch4_tables")

rows = [
    ["Erosion / retreat rate","NCERM National 2024 (NFI, 2105, present-day CC)",
     "Environment Agency","GeoPackage (vector)","Frontage polygons","OGL v3.0",
     "Cumulative erosion distance / 100 yr; partly reflects defences"],
    ["Elevation","OS Terrain 50 DTM","Ordnance Survey","ASCII Grid (raster)","50 m",
     "OGL v3.0","Coarse; averages cliff-top and beach within segment"],
    ["Slope","Derived from OS Terrain 50","This study","GeoTIFF (raster)","50 m",
     "OGL v3.0","Inherits DTM resolution; gentle values on flat coast"],
    ["Geomorphology","BGS Geology 625k superficial v4","BGS / UKRI",
     "GeoJSON via OGC API (vector)","1:625,000","OGL v3.0",
     "Coarse; near-uniform (all soft Quaternary) on this coast"],
    ["Shoreline validation","Brooks & Spencer (2010) DSAS rates","Published literature",
     "Tabulated rates","10 m transects","Academic",
     "Independent ground truth; covers northern frontage only"],
]
cols = ["Indicator","Dataset","Provider","Format","Resolution","Licence","Key limitation"]
tab = pd.DataFrame(rows, columns=cols)

pd.set_option("display.width", 260); pd.set_option("display.max_colwidth", 60)
print("TABLE 4.2  Open datasets used to build the vulnerability classification\n")
print(tab.to_string(index=False))
tab.to_csv(os.path.join(TAB, "table_4_2_datasets.csv"), index=False)
print("\nSaved: ch4_tables/table_4_2_datasets.csv")
