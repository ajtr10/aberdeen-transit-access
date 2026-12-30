# Learning Notes – Aberdeen Transit Access

## Session 1 – 22 Dec 2026: Project setup

### Conda environment
- A separate box with its own Python and libraries, just for this project.
- Why: geospatial libraries (GDAL, PROJ) often clash. An environment keeps
  versions isolated, so one project can't break another.
- `environment.yml` lists everything, so anyone can rebuild my setup with:
  `conda env create -f environment.yml`
- Switch into it with: `conda activate transit-access`

### Libraries
- geopandas – tables with a geometry column (like an ArcGIS attribute table in code)
- pyogrio – reads/writes GIS files (shapefile, GeoPackage, GeoJSON)
- osmnx – downloads street networks from OpenStreetMap
- networkx – graph maths: streets = edges, junctions = nodes, shortest paths
- matplotlib – quick plots to check results
- folium – interactive web maps from Python
- mapclassify – map classes (quantiles, natural breaks)
- jupyterlab – notebooks for exploring step by step

### Folder structure
- src/ – Python scripts
- data/raw/ – original data, never edited (can always start again)
- data/processed/ – cleaned outputs from scripts
- docs/ – web map (GitHub Pages uses this folder)

### Git and GitHub
- .gitignore – files Git should never upload (cache, large data)
- Data is not on GitHub: it's large, and scripts can download it again
- .gitkeep – empty file so Git keeps empty folders
- git add = choose changes, git commit = save a snapshot, git push = upload
- Commit small steps often – shows real progress

### Problems I fixed
- `conda` not recognised → ran `conda init powershell`, restarted VS Code
- Typed a command into environment.yml by mistake → install failed.
  Lesson: editor changes files, terminal runs commands.
- `conda activate` uses the environment name in the file, not the folder name

## Session 2 – 26 Dec 2026: Exploring bus stop data

- NaPTAN CSV has 1,613 records, but only 1,345 are active on-street bus stops (StopType BCT, Status active).
- 251 stops are inactive (closed). Leaving them in would make some areas look better served than they are.
- Always explore data first (value_counts) before filtering, so I know what I'm removing.
- Paths use pathlib and the script's own location, so the code runs on any computer.
- CRS: WGS84 (EPSG:4326) is in degrees; British National Grid (EPSG:27700) is in metres. Use metres for distances.

## Session 3 – 29 Dec 2026: Cleaning and projecting bus stops

### What the script does (src/prepare_stops.py)
1. Reads NaPTAN CSV (1,613 records)
2. Filters active on-street bus stops (StopType BCT, Status active) → 1,345
3. Keeps only needed columns (ATCOCode is the unique ID; two stops can share a name, e.g. one each side of the road)
4. Builds point geometry from Longitude (x) and Latitude (y), labelled EPSG:4326
5. Converts to British National Grid (EPSG:27700, metres) with to_crs
6. Saves as GeoPackage (one file, no column-name limit, unlike shapefiles)

### Key ideas
- Setting the CRS labels the coordinates; to_crs actually converts them
- x = longitude, y = latitude (common mistake to swap them)
- GeoDataFrame = table + geometry column

### Bugs I fixed
- KeyError 'Sreet' → typo in column name. Read tracebacks from the bottom up; find the line in my own file.
- Filter returned 0 rows, and the script still saved an empty file (silent bug).
  Tested each condition separately with .sum(): both worked alone.
  Cause: "Active" vs "active" (text matching is case-sensitive).
  Fix: corrected value, added assert so the script fails loudly if the result is empty.
- pandas was loading from outside the environment (AppData\Roaming\Python).
  Fix: conda env config vars set PYTHONNOUSERSITE=1

  ## Session 4 – 30 Dec 2026: Walking network

- A street network is a graph: nodes = junctions, edges = street segments (each with length in metres).
- Shortest walking route = edges with the smallest total length (Dijkstra's algorithm).
- Better than 400 m buffers: buffers ignore rivers, railways and dead-ends.
- Got the Aberdeen City boundary with ox.geocode_to_gdf and buffered it by 1 km (edge effect: people near the boundary can use stops just outside it).
- Buffered in metres (EPSG:27700), then converted back to degrees, because OSMnx downloads in lat/lon.
- network_type="walk" keeps only walkable streets.
- Result: 40,054 nodes and 103,498 edges. Edges are stored once per direction, so about half are real street segments.