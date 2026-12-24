# Seattle buildings and canopy height above ground

Across 74,683 cells in Seattle’s South Campus area, median height above terrain was 10.66 ft. The highest tenth of cells reached about 68 ft or more.

![North-up map of median height above terrain](map.png)

**Height in feet** · Red below zero · Dark blue 0–2 · Blue 2–10 · Teal 10–25 · Turquoise 25–50 · Green 50–100 · Yellow 100 or more · Gray missing

## From elevation to height

Subtracting ground elevation from surface elevation removes the underlying slope. The resulting map shows the height of roofs, tree crowns and other objects relative to nearby ground. Height alone cannot distinguish trees from buildings.

The 129 negative cell medians are flagged in red. They warrant inspection of ground interpolation and alignment before use in a height inventory. They remain in the reported statistics.

## Method and data

The normalized South Campus airborne LiDAR surface uses a one-foot grid. Each output cell contains the median of valid heights in a 10 by 10 block. This reduces the influence of isolated peaks. Two incomplete rows and six incomplete columns at the edges were trimmed from the source raster before aggregation.

The CSV is a north-up grid without headers, with a 10-foot cell size and approximate upper-left corner (1193663.08, 852400.69) in EPSG:2286. Columns run east and rows south. Heights are rounded to 0.01 ft. Missing cells use `nan`. The script regenerates the map and computes statistics from the grid.

## Reproduce the summary

Run `python analyze.py` with Python 3.10 or newer. The script uses the standard library and reads the included data files.

- [grid.csv](grid.csv)
