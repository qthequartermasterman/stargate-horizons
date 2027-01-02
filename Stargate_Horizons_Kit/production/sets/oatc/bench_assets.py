"""Cache the CC0 references for W or X locally. No imports into the master."""

import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

out = (
    Path(__file__).resolve().parent / "build" / ("X" if "cluster" in sys.argv else "W")
)
out.mkdir(parents=True, exist_ok=True)


def fetch(path, url, size=None):
    if path.is_file() and (size is None or path.stat().st_size == size):
        return path
    path.parent.mkdir(exist_ok=True, parents=True)
    temp = path.with_name(path.name + ".part")
    subprocess.run(
        [
            "curl",
            "-fsSL",
            "--retry",
            "3",
            "-A",
            "OATC standing set / material study",
            "--max-time",
            "180",
            url,
            "-o",
            str(temp),
        ],
        check=True,
    )
    if size and temp.stat().st_size != size:
        raise ValueError(path)
    temp.replace(path)
    return path


def asset(name):
    return json.loads(
        fetch(
            out / (name + ".json"), "https://api.polyhaven.com/files/" + name
        ).read_bytes()
    )


def download(pair):
    name, item = pair
    dest = (out / name).resolve()
    if not dest.is_relative_to(out) or not item["url"].startswith(
        "https://dl.polyhaven.org/"
    ):
        raise ValueError(name)
    fetch(dest, item["url"], item["size"])


files = {}
cluster = "cluster" in sys.argv
models = (
    ["potted_plant_04", "clipboard", "vintage_stapler"]
    if cluster
    else ["binder_notebook", "stationery_supplies"]
)
for name in models:
    model = asset(name)["blend"]["2k" if cluster else "4k"]["blend"]
    files[name + ".blend"] = model
    files.update(model["include"])
if not cluster:
    wood = asset("wood_table_001")

    for channel in ["Diffuse", "Rough", "nor_gl"]:
        files[channel + ".jpg"] = wood[channel]["4k"]["jpg"]

    leather = asset("brown_leather")

    for channel in ["Diffuse", "Rough", "nor_gl"]:
        files["pad_" + channel + ".jpg"] = leather[channel]["4k"]["jpg"]

with ThreadPoolExecutor(5) as pool:
    list(pool.map(download, files.items()))
print(len(files), "asset files verified")
