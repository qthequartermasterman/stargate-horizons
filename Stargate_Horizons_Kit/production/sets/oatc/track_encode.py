"""Encode every Workbench frame of the silent T take, with no interpolation."""

import subprocess
from pathlib import Path

from imageio_ffmpeg import get_ffmpeg_exe

root = Path(__file__).resolve().parent / "build" / "T"
frames = 1277
for i in range(1, frames + 1):
    p = root / f"frame_{i:04}.png"
    if not p.is_file() or p.stat().st_size < 100:
        raise FileNotFoundError(p)
subprocess.run(
    [
        get_ffmpeg_exe(),
        "-hide_banner",
        "-loglevel",
        "error",
        "-y",
        "-framerate",
        "24",
        "-start_number",
        "1",
        "-i",
        "frame_%04d.png",
        "-frames:v",
        str(frames),
        "-c:v",
        "libx264",
        "-preset",
        "fast",
        "-crf",
        "16",
        "-g",
        "24",
        "-pix_fmt",
        "yuv420p",
        "-movflags",
        "+faststart",
        "OATC-Arrival.mp4",
    ],
    cwd=root,
    check=True,
)
