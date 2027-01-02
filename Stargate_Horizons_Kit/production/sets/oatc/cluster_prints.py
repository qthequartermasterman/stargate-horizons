"""Original fictional episode dressing, shared reference DNV 041."""

from math import sin
from pathlib import Path
from random import Random

from PIL import Image, ImageDraw, ImageFont

out = Path(__file__).resolve().parent / "build" / "X"
out.mkdir(exist_ok=True, parents=True)
rng = Random(41)
ink = "#213745"
blue = "#296283"
rust = "#aa492d"
teal = "#21695d"


def label(x, y, text, size=23, color=ink):
    d.text((x, y), text, fill=color, font=ImageFont.load_default(size))


for i, title in enumerate(
    [
        "Review and release",
        "Activity by account",
        "Device inspection",
        "Outgoing transfers",
        "Interview summary",
    ]
):
    im = Image.new("RGB", (850, 1100), "#faf9f4")
    d = ImageDraw.Draw(im)
    label(
        52, 55, "DENVER    /    OATC                                     FIELD COPY", 20
    )
    label(680, 55, "DNV   041", 21)
    d.line((52, 96, 798, 96), ink, 3)
    label(50, 126, title, 46)
    label(
        54,
        197,
        [
            "SUPERVISOR REVIEW",
            "FINANCIAL ANALYSIS",
            "EXAMINER WORKSHEET",
            "DISBURSEMENT LEDGER",
            "FOLLOW-UP",
        ][i],
        19,
        teal,
    )
    if i in (1, 3):
        for j in range(21):
            y = 264 + j * 33
            if j % 2 == 0:
                d.rectangle((50, y, 800, y + 32), "#e0e7e6")
            if j in (6, 13, 15):
                d.rectangle((399, y, 799, y + 30), "#fce798")
            vals = (
                ["POSTED", "ENTRY", "REFERENCE", "AMOUNT"]
                if j == 0
                else [
                    f"06/{j + 2:02}",
                    "Transfer" if j % 4 else "Credit",
                    f"CO-{350 + j % 7}-{28 + i}",
                    f"{rng.randrange(1, 36):02},{rng.randrange(1000):03}.00",
                ]
            )
            for x, t in zip([62, 217, 408, 650], vals):
                label(x, y + 3, t, 19)
        d.ellipse((621, 685, 796, 729), outline=rust, width=3)
        label(53, 989, "Reconcile against the receiving account.", 22, blue)
    elif i == 2:
        label(52, 245, "ITEM  03    /    Receiver assembly", 28)
        d.rounded_rectangle((119, 330, 714, 634), 22, outline=ink, width=4)
        for x in (149, 647):
            for y in (368, 560):
                d.ellipse((x, y, x + 28, y + 28), outline=ink, width=4)
        for x, y, w, h in [
            (230, 367, 124, 91),
            (244, 503, 94, 94),
            (435, 396, 152, 165),
        ]:
            d.rectangle((x, y, x + w, y + h), outline=ink, width=4)
            for j in range(10):
                cy = y + 9 + j * (h - 18) / 9
                d.line((x - 16, cy, x, cy), ink, 4)
                d.line((x + w, cy, x + w + 16, cy), ink, 4)
        d.ellipse((399, 364, 625, 603), outline=rust, width=5)
        d.line((580, 586, 715, 687), rust, 3)
        label(535, 694, "Connector C", 24, rust)
        for j, t in enumerate(
            [
                "01     Housing intact",
                "02     Seal photographed",
                "03     Reader absent",
            ]
        ):
            label(59, 776 + 68 * j, t, 22)
            d.line((55, 816 + 68 * j, 795, 816 + 68 * j), "#adb5b7", 2)
    else:
        for j, t in enumerate(
            [
                "01      Property transfer",
                "02      Supporting records",
                "03      Specific follow-up",
            ]
        ):
            y = 268 + j * 180
            label(55, y, t, 24)
            for k in range(4):
                xx = 56
                while xx < rng.randint(635, 760):
                    w = rng.randint(13, 66)
                    d.line((xx, y + 51 + k * 23, xx + w, y + 51 + k * 23), "#70808b", 7)
                    xx += w + 9
        d.rectangle((55, 842, 795, 970), outline="#7c9295", width=2)
        label(72, 857, "Reviewed by", 20)
        label(608, 857, "Date", 20)
        d.line((72, 939, 552, 939), ink, 2)
        d.line((608, 939, 776, 939), ink, 2)
        label(605, 192, "PENDING", 22, rust)
    d.line((54, 1031, 794, 1031), ink, 2)
    label(54, 1044, "WORKING FILE    /    041", 16)
    label(743, 1044, f"0{i + 1}", 16)
    im.save(out / f"leaf{i}.png")
# A small layered mountain print for the personal frame.
im = Image.new("RGB", (900, 580))
d = ImageDraw.Draw(im)
for y in range(580):
    a = min(y / 358, 1)
    d.line(
        (0, y, 900, y),
        tuple(int(x * (1 - a) + z * a) for x, z in zip((44, 89, 115), (253, 184, 109))),
    )
d.ellipse((553, 118, 692, 257), fill="#ffe4a5")
for j, col in enumerate(["#b46851", "#785358", "#394557", "#172c3b"]):
    pts = [
        (
            x,
            224
            + j * 65
            + 42 * sin(x * 0.01 + j * 2)
            + 15 * sin(x * 0.041)
            + rng.uniform(-7, 7),
        )
        for x in range(901)
    ]
    d.polygon(pts + [(900, 580), (0, 580)], fill=col)
    if j == 3:
        for x, y in pts[::4]:
            h = rng.uniform(9, 70)
            d.polygon([(x - 8, y + 13), (x, y - h), (x + 8, y + 13)], fill=col)
im.save(out / "ridge.png")
