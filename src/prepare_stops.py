from pathlib import Path

import pandas as pd
import geopandas as gpd


# Paths: built from this file's location, so the script works on any computer
ROOT = Path(__file__).resolve().parents[1]
RAW_CSV = ROOT / "data" / "raw" / "NaPTAN_Aberdeen.csv"
OUTPUT = ROOT / "data" / "processed" / "bus_stops.gpkg"

# 1. Read the CSV into a table (a pandas DataFrame)
df = pd.read_csv(RAW_CSV, low_memory=False)
print("Rows in NapTAN:", len(df))

# 2. Look at what's inside before changing anything
print(df["StopType"].value_counts())
print(df["Status"].value_counts())

# 3. Keep only active on-street bus stops
stops = df[(df["StopType"] == "BCT") & (df["Status"] == "active")]
print("Active on-street bus stops:", len(stops))

# 4. Keep only the columns we need
stops = stops[["ATCOCode", "CommonName", "Street", "LocalityName", "Longitude", "Latitude"]]

# 5. Turn longitude/latitude into point geometry
gdf = gpd.GeoDataFrame(
    stops,
    geometry = gpd.points_from_xy(stops.Longitude, stops.Latitude),
    crs = "EPSG:4326"
)

# 6. Project to British National Grid (metres)
gdf = gdf.to_crs("EPSG:27700")
print("CRS:", gdf.crs)
print(gdf.head())

# 7. Save as a GeoPackage
gdf.to_file(OUTPUT, driver="GPKG")
print("Saved to:", OUTPUT)

