"""Compare level west views with a cylindrical projection. Requires Pillow."""

import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

out = Path(__file__).resolve().parent / "build"
sites = [(-104.969, 39.7436), (-104.964, 39.7451), (-104.9605, 39.7478)]
tiles = Image.new("RGB", (1280, 1280))
for x in range(209, 214):
    for y in range(386, 391):
        tiles.paste(
            Image.open(out / f"{x}-{y}.png"), ((x - 209) * 256, (y - 386) * 256)
        )


def pixel(lon, lat):
    return ((lon + 180) / 360 * 1024 - 209) * 256, (
        (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) * 512 - 386
    ) * 256


def height(x, y):
    a, b, c = tiles.getpixel((int(x), int(y)))
    return a * 256 + b + c / 256 - 32768


roofs = json.loads((out / "roofs.json").read_text())


def study(lon, lat):
    px, py = pixel(lon, lat)
    floor = height(px, py) + 81

    def project(x, y, z):
        return math.degrees(math.atan2(y, -x)), math.degrees(
            math.atan2(z - 1.6, math.hypot(x, y))
        )

    blocks = []
    for feature in roofs:
        p = feature["properties"]
        ring = [
            ((x - lon) * 85700, (y - lat) * 111035)
            for x, y in feature["geometry"]["coordinates"][0][:-1]
        ]
        ground = p["Ground_Elevation"] * 0.3048 - floor
        top = ground + p["Bldg_Height"] * 0.3048
        if min(math.hypot(x, y) for x, y in ring) > 55:
            blocks.append((ring, ground, top, p["OBJECTID"]))
    terrain = []
    for j in range(0, 1280, 3):
        row = []
        for i in range(0, int(px) + 55, 3):
            x, y = (i + 0.5 - px) * 117.55, (py - j - 0.5) * 117.55
            z = height(i, j) - floor - (x * x + y * y) / 12742000
            row.append((x, y, z))
        terrain.append(row)
    return blocks, terrain, project, floor


if __name__ == "__main__":
    sheet = Image.new("RGB", (1800, 1110), "#102532")
    pen = ImageDraw.Draw(sheet)

    def label(x, y, msg, size=26):
        pen.text((x, y), msg, font=ImageFont.load_default(size), fill="#eef4f2")

    label(
        38,
        20,
        "OATC    /    CITY PARK WEST      +      FLOOR 20      /      LOOKING WEST",
        31,
    )
    for k, site in enumerate(sites):
        blocks, terrain, project, floor = study(*site)
        y0 = 120 + k * 310
        label(
            40,
            y0 - 46,
            f"{'ABC'[k]}     {site[1]:.4f} N    {abs(site[0]):.4f} W       |       camera elevation {floor + 1.6:.0f} m",
        )
        pen.rectangle((40, y0, 1760, y0 + 245), "#c9e2e8")

        def point(v, project=project, y0=y0):
            a, h = project(*v)
            return 900 + a * 24, y0 + max(0, min(245, 151 - h * 24))

        for i in range(len(terrain[0]) - 56):
            pts = [point(row[i]) for row in terrain]
            pts = [p for p in pts if 40 <= p[0] <= 1760]
            if pts:
                pen.polygon(
                    pts + [(pts[-1][0], y0 + 245), (pts[0][0], y0 + 245)],
                    "#91b2c0" if i < 700 else "#789eab",
                )
        for ring, g, z, ident in sorted(blocks, key=lambda b: b[0][0][0]):
            pts = [point((x, y, z)) for x, y in ring]
            left, right = min(pts)[0], max(pts)[0]
            if left < 40 or right > 1760:
                continue
            color = (
                "#b56339"
                if ident in [6623, 13900, 8033]
                else "#335768"
                if ring[0][0] < -1500
                else "#173d4a"
            )
            pen.rectangle((left, min(y for x, y in pts), right, y0 + 245), color)
        pen.line((900, y0, 900, y0 + 16), "#163e4d", 3)
    label(
        40,
        1047,
        "72 degrees   /   center tick = west   /   copper = three tallest roof sections   /   approximate envelopes",
        22,
    )
    label(
        40,
        1078,
        "DRCOG Building Roofprints 2024 (CC BY 3.0)    +    Mapzen terrain tiles. See BLOCKOUT.md for credits.",
        19,
    )
    sheet.save(out / "sites.png")
    blocks, terrain, _, floor = study(*sites[1])
    (out / "geo.json").write_text(json.dumps([blocks, terrain, floor]))
