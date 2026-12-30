from pathlib import Path
import osmnx as ox

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data" / "processed" / "walk_network.graphml"

# 1. Get Aberdeen City's boundary from OpenStreetMap
area = ox.geocode_to_gdf("Aberdeen City, Scotland")
print("Boundary CRS:", area.crs)

# 2. Expand it by 1 km so people near the edge can reach stops just outside
area_bng = area.to_crs("EPSG:27700")
area_bng["geometry"] = area_bng.buffer(1000)
polygon = area_bng.to_crs("EPSG:4326").geometry.iloc[0]

# 3. Download every walkable street inside that area
print("Downloading walking network... (a few minutes)")
G = ox.graph_from_polygon(polygon, network_type="walk")
print("Nodes:", G.number_of_nodes(), " Edges:", G.number_of_edges())