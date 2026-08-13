import os, geopandas as gpd, pandas as pd
OUT = os.path.expanduser("~/suffolk_cvi/outputs")
TAB = os.path.join(OUT, "ch4_tables")

seg = gpd.read_file(os.path.join(OUT, "segments_final.gpkg"))
PLACE = {"BEN":"Benacre","COV":"Covehithe","SWD":"Southwold",
         "DUN":"Dunwich","MIN":"Minsmere","ALB":"Thorpeness"}
ORDER = ["Benacre","Covehithe","Southwold","Dunwich","Minsmere","Thorpeness"]
seg["Place"] = seg["place"].map(PLACE)

# dominant geology per place
dom_geol = (seg.groupby("Place")["lex_d"]
              .agg(lambda s: s.value_counts().index[0]))

agg = seg.groupby("Place").agg(
    n=("frontageid","count"),
    retreat=("retreat_m_yr","mean"),
    elev=("mean_elev","mean"),
    slope=("mean_slope","mean"),
).round({"retreat":2,"elev":1,"slope":1})
agg["Dominant geology"] = dom_geol
agg = agg.reindex(ORDER).reset_index()
agg.columns = ["Place","n","Mean retreat (m/yr)","Mean elev (m)",
               "Mean slope (deg)","Dominant geology"]

pd.set_option("display.width",200); pd.set_option("display.max_colwidth",30)
print("TABLE 4.4  Indicator summary by place (north to south)\n")
print(agg.to_string(index=False))
agg.to_csv(os.path.join(TAB,"table_4_4_by_place.csv"), index=False)
print("\nSaved: ch4_tables/table_4_4_by_place.csv")
