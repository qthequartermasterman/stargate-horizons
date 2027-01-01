"""Download just the study area. Run with Python 3 and curl."""

import json
import subprocess
from pathlib import Path
from urllib.parse import urlencode

root = Path(__file__).resolve().parent / "build"
root.mkdir(exist_ok=True)
base = "https://gis.drcog.org/server/rest/services/RDC/planimetrics_2024_building_roofprints_total/MapServer/0/query?"


def fetch(name, url):
    dest = root / name
    if not dest.exists():
        temp = dest.with_suffix(".part")
        subprocess.run(
            ["curl", "-fsSL", "--max-time", "90", "--retry", "2", url, "-o", temp],
            check=True,
        )
        if name.endswith(".json"):
            content = json.loads(temp.read_bytes())
            if not content.get("features"):
                raise RuntimeError(str(content)[:500])
        temp.replace(dest)
    return dest


params = {
    "f": "geojson",
    "geometry": "-105.025,39.716,-104.949,39.774",
    "geometryType": "esriGeometryEnvelope",
    "inSR": 4326,
    "outSR": 4326,
    "where": "Bldg_Height >= 45",
    "outFields": "OBJECTID,Bldg_Height,Ground_Elevation",
    "orderByFields": "OBJECTID",
    "resultRecordCount": 5000,
}
offset = 0
features = []
while True:
    path = fetch(
        f"roofs-{offset}.json", base + urlencode(dict(params, resultOffset=offset))
    )
    page = json.loads(path.read_bytes())
    features.extend(page["features"])
    if not page.get("properties", {}).get("exceededTransferLimit") and not page.get(
        "exceededTransferLimit"
    ):
        break
    offset = len(features)
print(len(features), "roof sections", features[0]["properties"], flush=True)
(root / "roofs.json").write_text(json.dumps(features))
for x in range(209, 214):
    for y in range(386, 391):
        fetch(
            f"{x}-{y}.png",
            f"https://elevation-tiles-prod.s3.amazonaws.com/terrarium/10/{x}/{y}.png",
        )
