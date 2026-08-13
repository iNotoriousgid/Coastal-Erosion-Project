import os, geopandas as gpd, pandas as pd
OUT = os.path.expanduser("~/suffolk_cvi/outputs")
TAB = os.path.join(OUT, "ch4_tables")

seg = gpd.read_file(os.path.join(OUT, "segments_final.gpkg"))
PLACE = {"BEN":"Benacre","COV":"Covehithe","SWD":"Southwold",
         "DUN":"Dunwich","MIN":"Minsmere","ALB":"Thorpeness"}
ORDER = ["Benacre","Covehithe","Southwold","Dunwich","Minsmere","Thorpeness"]
seg["Place"] = seg["place"].map(PLACE)

ct = pd.crosstab(seg["Place"], seg["cls_relative"]) \
       .reindex(index=ORDER, columns=["Low","Medium","High"], fill_value=0)
ct["n"] = ct.sum(axis=1)
# add mean baseline CVI for context
ct["Mean CVI"] = seg.groupby("Place")["cvi_W1_baseline"].mean().reindex(ORDER).round(2)
ct = ct.reset_index()

print("TABLE 4.7  Relative vulnerability class by place (frontage counts)\n")
print(ct.to_string(index=False))
print("\nHigh-relative concentrated at Covehithe/Southwold (soft, active cliffs);")
print("Low-relative at Minsmere/Dunwich (sheltered, slower retreat).")
ct.to_csv(os.path.join(TAB,"table_4_7_class_by_place.csv"), index=False)
print("\nSaved: ch4_tables/table_4_7_class_by_place.csv")
