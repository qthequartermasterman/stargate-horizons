"""Fictional paper inserts for the H blocking study."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

out = Path(__file__).resolve().parent / "build" / "H"
out.mkdir(parents=True, exist_ok=True)
ink = "#203644"
teal = "#186960"
rust = "#b7442c"


def label(x, y, value, size, color=ink):
    draw.text((x, y), value, font=ImageFont.load_default(size), fill=color)


for index, title in enumerate(("Transfer timeline", "Device inventory")):
    im = Image.new("RGB", (1300, 748), "#faf9f0")
    draw = ImageDraw.Draw(im)
    draw.rectangle((0, 0, 1300, 102), ink)
    label(34, 19, title, 54, "white")
    label(1025, 36, "DNV    /    041", 29, "white")
    if not index:
        draw.line((83, 344, 1213, 344), ink, 6)
        for i, (time, note) in enumerate(
            [
                ("08:12", "Check-in"),
                ("08:26", "Dock 2"),
                ("08:41", "Signal lost"),
                ("09:03", "Pickup"),
                ("09:17", "Scan"),
            ]
        ):
            x = 110 + i * 264
            color = rust if i == 2 else teal
            draw.line((x, 276, x, 410), color, 4)
            draw.ellipse((x - 18, 326, x + 18, 362), fill=color)
            label(x - 65, 197, time, 49, color)
            label(x - 79, 427, note, 32)
        draw.rounded_rectangle((530, 155, 790, 518), 20, outline=rust, width=6)
        label(38, 610, "Open question", 31, rust)
        label(336, 602, "Who had the case between scans?", 44)
    else:
        for i, (name, source, status) in enumerate(
            [
                ("Receiver", "Dock 2", "Logged"),
                ("Power cell", "Dock 2", "Logged"),
                ("Relay", "Transit case", "Missing"),
                ("Reader", "Vehicle", "Logged"),
            ]
        ):
            y = 146 + 143 * i
            c = rust if i == 2 else teal
            draw.line((28, y + 112, 1272, y + 112), "#bcc5c5", 3)
            label(35, y + 12, "0" + str(i + 1), 47, c)
            label(193, y + 12, name, 46)
            label(605, y + 18, source, 37)
            draw.rounded_rectangle((985, y + 5, 1258, y + 80), 8, c)
            label(1041, y + 20, status, 36, "white")
    im.save(out / ("board" + str(index) + ".png"))
