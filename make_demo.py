"""Rebuild the Studio practice place from ObbyPace.luau. Uses only Python 3."""
from pathlib import Path
from xml.etree import ElementTree as ET
import itertools

HERE = Path(__file__).resolve().parent
ids = itertools.count(1)
root = ET.Element("roblox", version="4")
for value in ["null", "nil"]:
    ET.SubElement(root, "External").text = value


def field(parent, kind, key, value):
    element = ET.SubElement(parent, kind, name=key)
    element.text = str(value)
    return element


def item(parent, kind, name):
    node = ET.SubElement(parent, "Item", {"class": kind, "referent": f"RBX{next(ids):032X}"})
    props = ET.SubElement(node, "Properties")
    field(props, "string", "Name", name)
    return node, props


def vector(parent, key, xyz, rotation=None):
    kind = "CoordinateFrame" if rotation else "Vector3"
    element = ET.SubElement(parent, kind, name=key)
    for axis, value in zip("XYZ", xyz):
        ET.SubElement(element, axis).text = str(value)
    if rotation:
        for i, value in enumerate(rotation):
            ET.SubElement(element, f"R{i//3}{i%3}").text = str(value)


identity = (1, 0, 0, 0, 1, 0, 0, 0, 1)
workspace, wp = item(root, "Workspace", "Workspace")
camera, cp = item(workspace, "Camera", "Camera")
field(wp, "Ref", "CurrentCamera", camera.get("referent"))
field(cp, "token", "CameraType", 0)
field(cp, "float", "FieldOfView", 55)
vector(cp, "CFrame", (0, 88, 66), (1, 0, 0, 0, 0.6, 0.8, 0, -0.8, 0.6))
vector(cp, "Focus", (0, 0, 0), identity)
checkpoints, _ = item(workspace, "Folder", "Route")
track, _ = item(workspace, "Folder", "Practice track")


def part(parent, name, center, size, color, neon=False):
    _, props = item(parent, "Part", name)
    field(props, "bool", "Anchored", "true")
    field(props, "bool", "Locked", str(parent is track).lower())
    field(props, "token", "Material", 288 if neon else 272)
    field(props, "Color3uint8", "Color3uint8", 0xff000000 + int(color, 16))
    field(props, "token", "TopSurface", 0)
    field(props, "token", "BottomSurface", 0)
    vector(props, "size", size)
    vector(props, "CFrame", center, identity)


part(track, "Deck", (0, -0.5, 0), (134, 1, 26), "1A2334")
for z in (-12, 12):
    part(track, "Rail", (0, 0.25, z), (134, 0.5, 0.3), "7088A8")
for x in range(-60, 61, 4):
    part(track, "Mark", (x, 0.03, -10), (0.25, 0.06, 1.8 if x % 20 == 0 else 0.7), "98ADCE")
for name, x, color in [("01 Crystal", 18.5, "BC92FF"), ("02 Gold", 55.5, "FFD36A"),
                       ("03 Home", -55.5, "B9F677")]:
    part(checkpoints, name, (x, 0.2, 0), (8, 0.4, 15), color)
    for z in (-8.5, 8.5):
        part(track, "Light", (x, 0.12, z), (8, 0.24, 0.35), color, True)

storage, _ = item(root, "ServerStorage", "ServerStorage")
_, script = item(storage, "Script", "ObbyPace")
field(script, "ProtectedString", "Source", (HERE / "ObbyPace.luau").read_text(encoding="utf-8"))
ET.indent(root, space="  ")
tree = ET.ElementTree(root)
tree.write(HERE / "ObbyPace.rbxlx", encoding="utf-8", xml_declaration=True)
