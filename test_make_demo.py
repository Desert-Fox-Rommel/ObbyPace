"""Check the route distances in the practice place built by make_demo.py.

Run from the project directory: python3 -m unittest -v test_make_demo
"""
import math
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

REPO = Path(__file__).resolve().parent


def item_name(item):
    return item.findtext("Properties/string[@name='Name']")


def horizontal_position(pad):
    cframe = pad.find("Properties/CoordinateFrame[@name='CFrame']")
    return float(cframe.findtext("X")), float(cframe.findtext("Z"))


class PracticeRouteTest(unittest.TestCase):
    def setUp(self):
        # make_demo.py writes next to itself, so run a copy to keep the
        # committed ObbyPace.rbxlx untouched.
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.workdir = Path(temp.name)
        self.generator = self.workdir / "make_demo.py"
        for filename in ("make_demo.py", "ObbyPace.luau"):
            shutil.copy(REPO / filename, self.workdir)

    def route_distances(self):
        subprocess.run([sys.executable, str(self.generator)], check=True)
        root = ET.parse(self.workdir / "ObbyPace.rbxlx").getroot()
        routes = [item for item in root.iter("Item")
                  if item.get("class") == "Folder" and item_name(item) == "Route"]
        self.assertEqual(len(routes), 1)

        pads = routes[0].findall("Item")
        self.assertEqual([item_name(pad) for pad in pads],
                         ["01 Crystal", "02 Gold", "03 Home"])
        points = [horizontal_position(pad) for pad in pads]
        return [math.dist(a, b) for a, b in zip(points, points[1:])]

    def assert_distances(self, expected):
        actual = self.route_distances()
        self.assertEqual(len(actual), len(expected))
        for got, want in zip(actual, expected):
            self.assertAlmostEqual(got, want)

    def test_route_distances(self):
        self.assert_distances([37, 111])

    def test_moving_middle_pad_changes_distances(self):
        source = self.generator.read_text(encoding="utf-8")
        original = '("02 Gold", 55.5,'
        self.assertEqual(source.count(original), 1)
        moved = source.replace(original, '("02 Gold", 50.5,')
        self.generator.write_text(moved, encoding="utf-8")

        self.assert_distances([32, 106])


if __name__ == "__main__":
    unittest.main()
