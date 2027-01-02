"""Fetch the CC0 sky and finishes, plus the low roof sections west of Site B."""

import json
import subprocess
from pathlib import Path
from urllib.parse import urlencode

out = Path(__file__).resolve().parent / "build" / "U"
out.mkdir(parents=True, exist_ok=True)


def get(file, url):
    dest = out / file
    if not dest.exists():
        tmp = dest.with_suffix(".part")
        subprocess.run(
            [
                "curl",
                "-fsSL",
                "--retry",
                "2",
                "--max-time",
                "90",
                "-A",
                "OATC set study/1.0",
                "-o",
                str(tmp),
                url,
            ],
            check=True,
        )
        if file.endswith(".json"):
            assert "error" not in json.loads(tmp.read_bytes())
        tmp.replace(dest)
    return dest


get(
    "sky.hdr",
    "https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/4k/kloofendal_48d_partly_cloudy_puresky_4k.hdr",
)
for asset in ("oak_veneer_01", "concrete_wall_004"):
    for kind, suffix in [("Diffuse", "diff"), ("Rough", "rough"), ("nor_gl", "nor_gl")]:
        get(
            f"{asset}_{kind}.jpg",
            f"https://dl.polyhaven.org/file/ph-assets/Textures/jpg/2k/{asset}/{asset}_{suffix}_2k.jpg",
        )
query = {
    "f": "geojson",
    "geometry": "-105.005,39.73,-104.963,39.76",
    "geometryType": "esriGeometryEnvelope",
    "inSR": 4326,
    "outSR": 4326,
    "where": "Bldg_Height < 45",
    "outFields": "OBJECTID,Bldg_Height,Ground_Elevation",
    "orderByFields": "OBJECTID",
    "resultRecordCount": 3000,
}
base = "https://gis.drcog.org/server/rest/services/RDC/planimetrics_2024_building_roofprints_total/MapServer/0/query?"
roofs = []
while True:
    path = get(
        f"lower-{len(roofs)}.json",
        base + urlencode(dict(query, resultOffset=len(roofs))),
    )
    page = json.loads(path.read_bytes())
    roofs.extend(page["features"])
    if not page.get("properties", {}).get("exceededTransferLimit") and not page.get(
        "exceededTransferLimit"
    ):
        break
    assert page["features"] and len(roofs) < 50000
assert len({f["properties"]["OBJECTID"] for f in roofs}) == len(roofs)
(out / "lower.json").write_text(json.dumps(roofs))
print(len(roofs), "low roofs")
