import os, geopandas as gpd, pandas as pd
OUT = os.path.expanduser("~/suffolk_cvi/outputs")
TAB = os.path.join(OUT, "ch4_tables")

seg = gpd.read_file(os.path.join(OUT, "segments_final.gpkg"))
rp = seg.geometry.representative_point()
seg["easting"] = rp.x.round(0).astype(int)
seg["northing"] = rp.y.round(0).astype(int)

PLACE = {"BEN":"Benacre","COV":"Covehithe","SWD":"Southwold",
         "DUN":"Dunwich","MIN":"Minsmere","ALB":"Thorpeness (Aldeburgh PU)"}
t = seg.sort_values("northing", ascending=False).copy()
t["Place"] = t["place"].map(PLACE)
t["Defence"] = t["def_type"].replace("", "None / natural")

tab = t[["frontageid","Place","Defence","northing",
         "retreat_m_yr","mean_elev","mean_slope","lex_d"]].copy()
tab.columns = ["Frontage ID","Place","Defence type","Northing",
               "Retreat (m/yr)","Mean elev (m)","Mean slope (deg)","Superficial geology"]
tab = tab.round({"Retreat (m/yr)":2,"Mean elev (m)":1,"Mean slope (deg)":1})

pd.set_option("display.width", 220); pd.set_option("display.max_rows", None)
print("TABLE 4.1  Study frontages, Benacre -> Thorpeness (north to south)\n")
print(tab.to_string(index=False))
print(f"\nn = {len(tab)} frontages")

tab.to_csv(os.path.join(TAB, "table_4_1_frontages.csv"), index=False)
print("\nSaved: ch4_tables/table_4_1_frontages.csv")
