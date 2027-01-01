"""Original fictional graphics for the Season 1 investigation set. Pillow 10.1+."""

import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

out = Path(__file__).resolve().parent / "build" / "E"
out.mkdir(parents=True, exist_ok=True)
rng = random.Random(71)


def label(x, y, text, size=16, color="#dfebec"):
    d.text((x, y), text, fill=color, font=ImageFont.load_default(size))


def atlas(name, kind):
    global d
    im = Image.new("RGB", (1280, 720), "#142430")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 1280, 60), "#254255")
    label(25, 16, "OATC    /    DENVER      +      " + kind.upper(), 24)
    label(1090, 22, "LOCAL    •    08:42")
    for j, text in enumerate(
        [
            "Workspace",
            "Case files",
            "Attachments",
            "Field notes",
            "Timeline",
            "Reports",
            "Archive",
        ]
    ):
        y = 96 + j * 49
        if j == 0:
            d.rectangle((0, y - 10, 178, y + 30), "#347574")
        label(20, y, text, 18)

    def rows(x, y, n):
        for i in range(n):
            yy = y + i * 31
            d.line((x, yy + 25, x + 344, yy + 25), "#435769")
            label(x, yy, "DNV  " + str(rng.randrange(2100, 8000)), 14)
            label(
                x + 105,
                yy,
                rng.choice(["In review", "Filed", "Pending", "Verified"]),
                14,
                "#8fd9cc",
            )
            label(x + 244, yy, str(rng.randrange(2000, 300000) / 100), 14)

    rows(900, 141, 17)
    label(900, 95, "RECENT ACTIVITY", 18, "#eeb887")
    if name == "map":
        d.rectangle((192, 85, 866, 688), "#45626c")
        for i in range(28):
            x = 196 + i * 24
            d.line((x, 86, x, 686), "#9bafb5", 2)
            if i < 25:
                d.line((192, 90 + i * 24, 865, 90 + i * 24), "#9bafb5", 2)
        for i in range(10):
            d.line((193, 270 + i * 26, 360 + i * 30, 86), "#c0cbd2", 3)
        d.line(
            [(365, 687), (348, 530), (380, 438), (338, 321), (468, 175), (491, 86)],
            "#77b4cb",
            12,
        )
        d.line([(193, 426), (557, 426), (557, 280), (792, 280)], "#f4b374", 6)
        for x, y in [(320, 426), (557, 280), (792, 280)]:
            d.ellipse((x - 9, y - 9, x + 9, y + 9), "#e48249", "white", 2)
        label(214, 649, "FIELD   /   DENVER", 22)
    elif name == "notes":
        d.rectangle((260, 84, 809, 718), "#d8d9d2")
        label(303, 130, "INTERVIEW   /   FIELD NOTES", 23, "#263947")
        for row in range(21):
            yy = 200 + row * 22
            for j in range(7 if row % 6 != 5 else 4):
                x = 305 + j * 64
                d.line((x, yy, x + rng.randrange(30, 60), yy), "#5b6265", 5)
    elif name == "ledger":
        rows(202, 120, 18)
        for i in range(17):
            label(
                590,
                144 + 31 * i,
                rng.choice(["Credit", "Wire", "Deposit", "Debit"]),
                15,
            )
            label(755, 144 + 31 * i, f"{rng.uniform(2, 7000):,.2f}", 15, "#ebc378")
        label(202, 79, "TRANSACTION MATCHES", 19)
    elif name == "trace":
        for i in range(4):
            for j in range(9):
                label(
                    204,
                    96 + i * 142 + j * 14,
                    "   ".join(f"{rng.randrange(256):02X}" for _ in range(19)),
                    12,
                    ["#83e0cf", "#96b8da", "#e9c7a8", "#a7b8db"][i],
                )
    else:
        for j in range(16):
            d.line((207 + j * 43, 125, 207 + j * 43, 585), "#324958")
        for i in range(3):
            pts = []
            for x in range(640):
                peak = sum(
                    h / (1 + ((x - x0) / w) ** 2)
                    for x0, h, w in [
                        (94, 82, 14),
                        (248, 194, 6),
                        (420, 112, 13),
                        (482, 33, 6),
                    ]
                )
                pts.append(
                    (
                        210 + x,
                        565
                        - i * 108
                        - peak * rng.uniform(0.91, 1.07)
                        - rng.random() * 7,
                    )
                )
            d.line(pts, ["#e8a469", "#a2ece6", "#8cadf1"][i], 3)
        label(208, 92, "SAMPLE SERIES    /    COMPARISON", 19)
    im.save(out / (name + ".png"))


for key, title in [
    ("map", "Field locations"),
    ("ledger", "Account review"),
    ("trace", "Device image"),
    ("notes", "Interviews"),
    ("sample", "Materials lab"),
]:
    atlas(key, title)
for i, title in enumerate(
    [
        "INTERVIEW SUMMARY",
        "TRANSFER REPORT",
        "MATERIAL ANALYSIS",
        "DEVICE INVENTORY",
        "CASE REVIEW",
    ]
):
    im = Image.new("RGB", (400, 518), "#fffbee")
    d = ImageDraw.Draw(im)
    label(27, 24, "OATC     /     DENVER", 14, "#354955")
    label(27, 50, title, 23, "#182a35")
    d.rectangle((27, 91, 370, 95), "#284e64")
    for j in range(22):
        y = 120 + j * 15
        if j % 6 == 0:
            d.rectangle((27, y, 183, y + 6), "#546b76")
        else:
            for n in range(8):
                x = 27 + n * 43
                d.rectangle((x, y, x + rng.randint(13, 39), y + 3), "#86827d")
    label(28, 478, "DNV    /    04 - 0" + str(i + 1), 12, "#525960")
    im.save(out / f"form{i}.png")

# Repeating schematic facades. UV scale is measured on each survey polygon.
for i, wall in enumerate(["#916b53", "#adb0b0", "#475561", "#d4bea1", "#748895"]):
    im = Image.new("RGB", (768, 1024), wall)
    d = ImageDraw.Draw(im)
    for j in range(16):
        for k in range(16):
            x, y = 48 * k, 64 * j
            s = rng.randrange(-12, 22)
            rgb = (51 + s, 74 + s, 87 + s)
            w = [6, 5, 2, 9, 2][i]
            h = [12, 8, 3, 13, 4][i]
            d.rectangle((x + w, y + h, x + 48 - w, y + 64 - h), "#303538")
            d.rectangle((x + w + 2, y + h + 3, x + 46 - w, y + 62 - h), rgb)
            if rng.random() < 0.36:
                d.rectangle(
                    (x + w + 2, y + h + 3, x + 46 - w, y + rng.randint(22, 45)),
                    rng.choice(["#989795", "#66737b", "#8b8f8a"]),
                )
            d.line((x + 24, y + h, x + 24, y + 64 - h), "#384551", 2)
    im.save(out / f"tower{i}.png")

# Independent displays for Owen. These graphics contain only fictional prop data.
im = Image.new("RGB", (650, 1160), "#061419")
d = ImageDraw.Draw(im)
label(22, 22, "PARALLAX    /    SESSION   03", 28, "#71f2c0")
for r in range(46):
    y = 84 + r * 23
    label(20, y, f"{r + 1:02}", 16, "#697e95")
    if r % 7 == 0:
        label(
            72,
            y,
            rng.choice(
                [
                    "inventory   /   local",
                    "workspace   /   review",
                    "analysis   /   timeline",
                ]
            ),
            18,
            "#ffc678",
        )
    else:
        label(
            72,
            y,
            rng.choice(["segment", "capture", "block", "index", "region"]) + f"_{r:03}",
            17,
            "#64debf",
        )
        label(
            243,
            y,
            "  ".join(f"{rng.randrange(256):02X}" for _ in range(9)),
            16,
            "#a5bfdc",
        )
        label(570, y, "OK", 16, "#66f8bc")
im.save(out / "session.png")

im = Image.new("RGB", (1680, 720), "#081321")
d = ImageDraw.Draw(im)
label(34, 24, "OATC     /     DEVICE FORENSICS       +       EVENT CORRELATION", 26)
last_hub = None
for i in range(3):
    x = 35 + i * 391
    y = 109 + i % 2 * 197
    points = [(x + rng.randrange(350), y + rng.randrange(255)) for _ in range(21)]
    hub = (x + 175, y + 130)
    for pt in points:
        d.line((hub, pt), "#326476", 2)
        d.line((pt, rng.choice(points)), "#28505e", 1)
    for pt in [*points, hub]:
        r = 16 if pt == hub else rng.randrange(3, 11)
        d.ellipse(
            (pt[0] - r, pt[1] - r, pt[0] + r, pt[1] + r),
            "#efac4f" if pt == hub else "#69d6cb",
        )
    if i:
        d.line((last_hub, hub), "#cf9357", 3)
    last_hub = hub
for x in range(31, 1185, 7):
    d.line((x, 663, x, 663 - rng.randrange(4, 103)), "#60b9d2", 4)
for i in range(18):
    y = 90 + 33 * i
    d.rectangle((1240, y, 1640, y + 29), "#172739")
    label(
        1250,
        y + 4,
        f"08:{i + 12:02}      ITEM {i + 5:03}      "
        + rng.choice(["REVIEW", "SYNC", "MATCH"]),
        17,
        "#aff2db",
    )
im.save(out / "links.png")

im = Image.new("RGB", (960, 720), "#1e1729")
d = ImageDraw.Draw(im)
label(32, 24, "SIGNAL MONITOR   /   INPUT B", 24, "#fac576")
for j in range(240):
    x = 32 + int(j * 3.74)
    d.line(
        (
            x,
            289,
            x,
            289
            - rng.randrange(10, 87)
            - sum(int(120 / (1 + ((j - k) / 3) ** 2)) for k in (48, 105, 171)),
        ),
        "#f4bc59",
        3,
    )
    for i in range(92):
        val = rng.randrange(8, 70) + int(
            141 / (1 + ((j - rng.choice([48, 105, 171])) / 4) ** 2)
        )
        d.rectangle(
            (x, 308 + i * 4, x + 4, 311 + i * 4), (val, 30 + val // 2, 95 + val // 2)
        )
im.save(out / "signal.png")
