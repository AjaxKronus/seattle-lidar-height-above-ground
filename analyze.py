"""Generate a north-up thematic map from the included 10-foot grid."""
from pathlib import Path
from statistics import median, quantiles
from bisect import bisect_right
import csv, math, struct, zlib

base = Path(__file__).resolve().parent
with (base / "grid.csv").open() as source:
    rows = [list(map(float, row)) for row in csv.reader(source)]
values = [v for row in rows for v in row if math.isfinite(v)]
print("Cells", len(values), "Median", median(values), "90th percentile", quantiles(values, n=10, method="inclusive")[8])
print("Negative values", sum(v < 0 for v in values))
cuts = [0, 2, 10, 25, 50, 100]
colors = [bytes.fromhex(c) for c in ("ca5064", "102742", "1e516e", "197f89", "46baa6", "b5dc8a", "ffcf5f")]

def color(v):
    if not math.isfinite(v):
        return bytes.fromhex("edf0f2")
    return colors[bisect_right(cuts, v)]

def chunk(tag, content):
    return struct.pack(">I", len(content)) + tag + content + struct.pack(">I", zlib.crc32(tag + content))

# Three output pixels per grid cell, preserving the original aspect ratio.
width, height = 3 * len(rows[0]), 3 * len(rows)
pixels = b"".join((b"\0" + b"".join(color(v) * 3 for v in row)) * 3 for row in rows)
header = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
(base / "map.png").write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) +
    chunk(b"IDAT", zlib.compress(pixels)) + chunk(b"IEND", b""))
