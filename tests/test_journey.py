from html.parser import HTMLParser
import json
from pathlib import Path
import sys
import unittest
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from render_learning_path import render


class JourneyMarkup(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.targets = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        for attribute in ("href", "src"):
            if attribute in attrs:
                self.targets.append(attrs[attribute])
        if "data-copy" in attrs:
            self.targets.append("#" + attrs["data-copy"])


class JourneyTests(unittest.TestCase):
    def test_navigation_copy_targets_assets_and_source_guides_resolve(self):
        page = JourneyMarkup()
        page.feed((ROOT / "site/index.html").read_text(encoding="utf-8"))
        self.assertEqual(len(page.ids), len(set(page.ids)), "Duplicate DOM IDs")
        for target in page.targets:
            with self.subTest(target=target):
                url = urlsplit(target)
                if target.startswith("#"):
                    self.assertIn(url.fragment, page.ids)
                elif not url.scheme:
                    self.assertTrue((ROOT / "site" / unquote(url.path)).exists())
                elif url.netloc == "github.com":
                    prefix = "/maithreyinarayanan/Fabric-Healthcare-Copilot-Studio-Demo/"
                    self.assertTrue(url.path.startswith(prefix))
                    kind, ref, *parts = url.path[len(prefix):].split("/")
                    self.assertIn(kind, ("blob", "tree"))
                    self.assertEqual(ref, "main")
                    self.assertTrue((ROOT / unquote("/".join(parts))).exists())

    def test_diagram_and_editable_source_match_shared_layout(self):
        svg, source = render()
        directory = ROOT / "docs/images/architecture"
        self.assertEqual(svg, (directory / "healthcare-learning-path.svg").read_text(encoding="utf-8"))
        self.assertEqual(source, (directory / "healthcare-learning-path.excalidraw").read_text(encoding="utf-8"))
        drawing = json.loads(source)
        svg_root = ET.fromstring(svg)
        texts = [
            "".join(part.text or "" for part in node)
            for node in svg_root.findall("{http://www.w3.org/2000/svg}text")
        ]
        editable = [node["text"].replace("\n", "") for node in drawing["elements"] if node["type"] == "text"]
        self.assertEqual(texts, editable)
