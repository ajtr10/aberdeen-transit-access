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