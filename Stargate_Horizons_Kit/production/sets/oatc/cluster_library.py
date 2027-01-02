"""Publish independent, tabletop-origin prop collections from a clean X scene."""

from pathlib import Path

import bpy

s = bpy.context.scene
assert "147 • Cluster" in s.objects
target = Path(__file__).resolve().parent / "build" / "X" / "OATC-Props.blend"
sources = {
    "Compact keyboard": "Mechanical keyboard",
    "Wireless mouse": "Mouse",
    "Pen cup": "Stationery",
    "Notebook and pencil": "Pocket binder",
    "Coffee mug": "Stoneware",
    "Teal stapler": "vintage_stapler",
    "Desk lamp": "Marcus • lamp",
    "Mountain print": "Marcus • print",
    "File folder": "Maya • File 1",
    "Ring binder": "Maya • ledger 1",
    "Calculator": "Maya • calculator",
    "Succulent": "potted_plant_04",
    "Clipboard": "clipboard",
    "Digital calipers": "Elena • calipers",
    "Optical stand": "Elena • optics",
    "Numbered sample rack": "Elena • rack",
    "Soldering station": "Rework station",
    "Controller card": "Acquisition card",
    "Fume extractor": "Filter",
}
assets = set()


# Copy transforms in local space. Several older props store offsets in mesh data.
def clone(old, parent=None):
    new = old.copy()
    collection.objects.link(new)
    new.parent = parent
    if not parent:
        # Normalize support height even for controls authored at the centre of a prop.
        base = {
            "Mountain print": 0.31 * 0.3048,
            "Wireless mouse": -0.02 * 0.3048,
            "Compact keyboard": 0.0006,
            "Digital calipers": -0.0015 * 0.3048,
        }
        new.location = (0, 0, base.get(name, 0))
        new.rotation_euler = (0, 0, 0)
    for part in old.children:
        if not part.hide_render:
            clone(part, new)


for name, source in sources.items():
    collection = bpy.data.collections.new("OATC • " + name)
    clone(s.objects["MOVE • " + source])
    collection.asset_mark()
    collection.asset_data.description = (
        "OATC west bullpen | " + name + " | place at support height"
    )
    collection.asset_data.tags.new("OATC")
    assets.add(collection)
for key in [
    "W • Clear satin",
    "W • Matching lipping",
    "W • Grained mat",
    "W • Stock",
    "V • Machined alloy",
    "V • Moulded ABS",
    "V • Enamel",
    "V • Salt glaze",
    "V • Contact plating",
    "V • Elastomer",
]:
    m = bpy.data.materials[key]
    m.asset_mark()
    m.asset_data.tags.new("OATC")
    assets.add(m)
bpy.data.libraries.write(str(target), assets, fake_user=True, compress=True)
print(
    len(sources), "collections and", len(assets) - len(sources), "materials published"
)
