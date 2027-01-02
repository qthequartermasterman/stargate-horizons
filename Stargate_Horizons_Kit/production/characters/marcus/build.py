"""Download pinned dependencies, build and smoke-test the Marcus study on macOS."""

import hashlib
import os
import subprocess
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent
out = root / "build"
blender = os.environ.get("BLENDER", "/Applications/Blender.app/Contents/MacOS/Blender")
repo = out / "config/extensions/user_default"
repo.mkdir(parents=True, exist_ok=True)
(out / "home").mkdir(exist_ok=True)


def fetch(name, url, digest):
    archive = out / (name + ".zip")
    if not archive.is_file():
        temp = archive.with_suffix(".partial")
        subprocess.run(
            ["curl", "-fL", "--retry", "3", "-o", str(temp), url], check=True
        )
        if hashlib.sha256(temp.read_bytes()).hexdigest() != digest:
            raise ValueError(url)
        temp.replace(archive)
    if hashlib.sha256(archive.read_bytes()).hexdigest() != digest:
        raise ValueError(archive)
    dest = out / ("assets" if name == "system" else name)
    marker = dest / (".ready-" + digest)
    if not marker.exists():
        with zipfile.ZipFile(archive) as z:
            z.extractall(dest)
        marker.touch()


digest = "c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad"
fetch(
    "mpfb",
    f"https://extensions.blender.org/download/sha256:{digest}/add-on-mpfb-v2.0.18.zip",
    digest,
)
fetch(
    "system",
    "https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip",
    "b542127a8e25547c7c29c19f2d1d2adb9a664c80396ecd694095dbc8028a0107",
)
if not (repo / "mpfb").exists():
    (repo / "mpfb").symlink_to("../../../mpfb", target_is_directory=True)
for script, scene in [
    ("marcus", []),
    ("study", ["build/base.blend"]),
    ("verify", ["build/Marcus-Reed.blend"]),
]:
    subprocess.run(
        [
            blender,
            "-b",
            "--factory-startup",
            "--disable-autoexec",
            *scene,
            "--python-exit-code",
            "1",
            "-P",
            script + ".py",
        ],
        cwd=root,
        env=dict(
            os.environ,
            HOME=str(out / "home"),
            BLENDER_USER_RESOURCES=str(out / "config"),
        ),
        check=True,
    )
