"""Encode the full 24 fps route test, holding its last frame for one second."""

import subprocess
from pathlib import Path

from imageio_ffmpeg import get_ffmpeg_exe

root = Path(__file__).resolve().parent / "build" / "J"
for i in range(1, 337):
    if not (root / f"walk_{i:04}.png").is_file():
        raise FileNotFoundError(f"Missing walk frame {i}")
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
        "walk_%04d.png",
        "-vf",
        "trim=end_frame=336,tpad=stop_mode=clone:stop=24",
        "-frames:v",
        "360",
        "-c:v",
        "libx264",
        "-crf",
        "16",
        "-pix_fmt",
        "yuv420p",
        "-movflags",
        "+faststart",
        "OATC-Walk-01.mp4",
    ],
    cwd=root,
    check=True,
)
