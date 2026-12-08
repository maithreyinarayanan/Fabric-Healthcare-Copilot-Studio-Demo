from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
import unittest
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from render_learning_path import render

MODULES = [
    "00-prerequisites.md",
    "01-deploy-fabric.md",
    "02-explore-the-data-foundation.md",
    "03-prepare-semantic-model-for-ai.md",
    "04-ontology-and-relationships.md",
    "05-configure-the-two-data-agents.md",
    "06-connect-copilot-studio.md",
    "07-cowork-and-outcomes.md",
    "08-reconcile-and-cleanup.md",
]


def markdown_anchors(text):
    text = re.sub(r"^```.*?^```[^\n]*", "", text, flags=re.MULTILINE | re.DOTALL)
    anchors = set(re.findall(r'<a\s+id="([^"]+)"', text))
    duplicates = {}
    for heading in re.findall(r"^#{1,6}\s+(.+)", text, re.MULTILINE):
        heading = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", heading)
        slug = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        count = duplicates.get(slug, 0)
        duplicates[slug] = count + 1
        anchors.add(slug if count == 0 else f"{slug}-{count}")
    return anchors


class JourneyMarkup(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.targets = []
        self.text = []

    def handle_data(self, data):
        self.text.append(data)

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
    def test_primary_path_has_one_continue_link_and_bypasses_optional_tour(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        start = (ROOT / "GETTING_STARTED.md").read_text(encoding="utf-8")
        self.assertIn("](GETTING_STARTED.md)", readme)
        for index, name in enumerate(MODULES):
            with self.subTest(module=name):
                self.assertIn(f"](lab-guide/{name})", readme)
                self.assertIn(f"](lab-guide/{name})", start)
                text = (ROOT / "lab-guide" / name).read_text(encoding="utf-8")
                self.assertTrue(text.startswith(f"# Module {index}:"))
                for label in ("Outcome", "Who", "Before"):
                    self.assertIn(f"**{label}:", text)
                if index + 1 < len(MODULES):
                    continuations = re.findall(r"\[Continue:[^]]+\]\(([^)]+)\)", text)
                    next_index = 3 if index == 1 else index + 1
                    self.assertEqual(continuations, [MODULES[next_index]])
                self.assertIn("You should see", text)
                self.assertIn("If not", text)

    def test_optional_exploration_does_not_gate_model_preparation(self):
        tour = (ROOT / "lab-guide" / MODULES[2]).read_text(encoding="utf-8")
        model = (ROOT / "lab-guide" / MODULES[3]).read_text(encoding="utf-8")
        self.assertIn("optional learning tour, not a deployment step", tour)
        self.assertIn(f"](lab-guide/{MODULES[2]})", (ROOT / "GETTING_STARTED.md").read_text(encoding="utf-8"))
        before = next(line for line in model.splitlines() if "**Before:" in line)
        self.assertIn(f"]({MODULES[1]})", before)
        self.assertNotIn(f"]({MODULES[2]})", before)
        self.assertIn("<summary>Optional:", model)
        self.assertIn("manual model-owner preparation", model)
        agents = (ROOT / "lab-guide" / MODULES[5]).read_text(encoding="utf-8")
        self.assertIn("Build these yourself to learn the two data sources", agents)
        self.assertIn("Leave `HealthcareHLSAgent` and `HealthcareOntologyAgent`", agents)
        for section in ("## 1. Configure Analytics", "## 2. Configure Relationship"):
            actions = agents.split(section)[1].split("###")[0]
            self.assertIn("+ New item > Fabric data agent", actions)

    def test_primary_guide_links_fragments_assets_and_exact_path_case(self):
        pages = [ROOT / "README.md", ROOT / "GETTING_STARTED.md", ROOT / "docs/README.md"]
        pages += [ROOT / "lab-guide" / name for name in MODULES]
        pages += [ROOT / "docs/optional/PUBLISH_TO_MICROSOFT_365.md"]
        for page in pages:
            text = re.sub(
                r"^```.*?^```[^\n]*", "", page.read_text(encoding="utf-8"),
                flags=re.MULTILINE | re.DOTALL,
            )
            for target in re.findall(r"!?\[[^]\n]*\]\(([^)\n]+)\)", text):
                url = urlsplit(target)
                if url.scheme:
                    continue
                with self.subTest(page=page.relative_to(ROOT), target=target):
                    destination = (page.parent / unquote(url.path)).resolve() if url.path else page
                    self.assertTrue(destination.exists(), f"Missing {destination}")
                    if not destination.exists():
                        continue
                    relative = destination.relative_to(ROOT)
                    cursor = ROOT
                    for part in relative.parts:
                        self.assertIn(part, [child.name for child in cursor.iterdir()])
                        cursor /= part
                    if url.fragment and destination.suffix == ".md":
                        self.assertIn(
                            unquote(url.fragment),
                            markdown_anchors(destination.read_text(encoding="utf-8")),
                        )

    def test_optional_publication_and_old_entry_links_are_separate(self):
        optional = ROOT / "docs/optional/PUBLISH_TO_MICROSOFT_365.md"
        self.assertTrue(optional.read_text(encoding="utf-8").startswith("# Optional:"))
        for old, new in (
            ("07-publish-to-microsoft-365-copilot.md", "../docs/optional/PUBLISH_TO_MICROSOFT_365.md"),
            ("08-cowork-and-outcomes.md", MODULES[7]),
            ("09-cleanup.md", MODULES[8]),
        ):
            self.assertIn(f"]({new})", (ROOT / "lab-guide" / old).read_text(encoding="utf-8"))
        notebook = json.loads((ROOT / "Healthcare_Launcher.ipynb").read_text(encoding="utf-8"))
        introduction = "".join(notebook["cells"][0]["source"])
        self.assertIn("Module 6 connects your Fabric data agents", introduction)
        self.assertIn("Module 7 connects Cowork", introduction)
        self.assertNotIn("Cowork are optional", introduction)
        code = "\n".join("".join(cell["source"]) for cell in notebook["cells"] if cell["cell_type"] == "code")
        self.assertNotRegex(code, r'print\(".*Optional:.*Cowork')
        self.assertIn("lab-guide/08-reconcile-and-cleanup.md", code)
        for path, anchor in (
            ("README.md", "architecture"),
            ("README.md", "follow-the-demo"),
            ("lab-guide/00-prerequisites.md", "studio-package-and-cowork-readiness"),
            ("lab-guide/00-prerequisites.md", "3-check-microsoft-365-and-cowork-readiness"),
        ):
            self.assertIn(anchor, markdown_anchors((ROOT / path).read_text(encoding="utf-8")))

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
                    destination = ROOT / unquote("/".join(parts))
                    self.assertTrue(destination.exists())
                    if url.fragment and destination.suffix == ".md":
                        self.assertIn(
                            unquote(url.fragment),
                            markdown_anchors(destination.read_text(encoding="utf-8")),
                        )

    def test_revenue_cycle_is_a_scenario_in_the_healthcare_agent(self):
        studio = (ROOT / "lab-guide" / MODULES[6]).read_text(encoding="utf-8")
        self.assertIn("**Healthcare Intelligence Agent**", re.sub(r"\s+", " ", studio))
        self.assertIn("HealthcareAnalyticsAgent", studio)
        self.assertIn("HealthcareRelationshipAgent", studio)
        self.assertIn("## 6. Continue the Revenue Cycle workflow", studio)
        self.assertIn("reviewed in-chat payer-meeting briefing", studio)
        self.assertNotRegex(studio, r"(?i)Revenue Cycle Briefing Agent|import one|generate .+\.html")
        site = JourneyMarkup()
        site.feed((ROOT / "site/index.html").read_text(encoding="utf-8"))
        visible = " ".join(site.text)
        self.assertIn("Use Healthcare Intelligence Agent to summarize denial patterns", visible)
        self.assertNotIn("revenue-cycle-scorecard.html", visible)
        self.assertNotIn("separate packaged Revenue Cycle Briefing Agent", visible)
        _, source = render()
        labels = [
            node["text"] for node in json.loads(source)["elements"]
            if node["type"] == "text"
        ]
        self.assertEqual(labels.count("Healthcare Intelligence Agent"), 1)
        self.assertFalse(any("Briefing Agent" in label or "HTML scorecard" in label for label in labels))

    def test_customer_prose_calls_fabric_agents_data_agents(self):
        pages = [ROOT / "README.md", ROOT / "GETTING_STARTED.md"]
        pages += [ROOT / "lab-guide" / name for name in MODULES]
        for page in pages:
            with self.subTest(page=page.relative_to(ROOT)):
                text = page.read_text(encoding="utf-8")
                text = re.sub(r"<[^>]+>", "", text)
                text = re.sub(r"(!?\[[^]]*\])\([^)]+\)", r"\1", text)
                self.assertNotRegex(text, r"(?i)\bspecialists?\b")
        notebook = json.loads((ROOT / "Healthcare_Launcher.ipynb").read_text(encoding="utf-8"))
        introduction = "".join(notebook["cells"][0]["source"])
        self.assertIn("Healthcare Intelligence Agent", introduction)
        self.assertNotRegex(introduction, r"(?i)\bspecialists?\b|Revenue Cycle Briefing Agent")
        site = JourneyMarkup()
        site.feed((ROOT / "site/index.html").read_text(encoding="utf-8"))
        self.assertNotRegex(" ".join(site.text), r"(?i)\bspecialists?\b")

    def test_customer_copy_describes_the_workflow_without_editing_history(self):
        pages = [ROOT / "README.md", ROOT / "GETTING_STARTED.md", ROOT / "docs/README.md"]
        pages += [ROOT / "lab-guide" / name for name in MODULES]
        pages += [ROOT / "docs/scenarios/REVENUE_CYCLE_BUILDER_RUNBOOK.md"]
        for page in pages:
            with self.subTest(page=page.relative_to(ROOT)):
                text = re.sub(r"<[^>]+>", "", page.read_text(encoding="utf-8"))
                self.assertNotRegex(
                    text, r"(?i)Rafael|not another (?:required )?Studio agent|not a second agent to create",
                )
        start = (ROOT / "GETTING_STARTED.md").read_text(encoding="utf-8")
        self.assertLess(start.index("This guide walks you through"), start.index("## "))

    def test_claims_questions_keep_order_scope_and_runtime_payer(self):
        agents = (ROOT / "lab-guide" / MODULES[5]).read_text(encoding="utf-8")
        questions = [
            "How many claims were denied?",
            "Which payers have the most denied claims?",
            "Which payer has the highest denial rate?",
            "What are the most common denial reasons for that payer?",
        ]
        positions = [agents.index(f"`{question}`") for question in questions]
        self.assertEqual(positions, sorted(positions))
        investigation = agents.split("### Try Analytics: four questions")[1].split("<details>")[0]
        for safeguard in (
            "same conversation", "**previous turn**", "same period",
            "unrounded values", "choose one explicitly",
            "Replace `<payer>` with the actual payer selected in Analytics",
            "use your own results, not the screenshot's counts",
        ):
            self.assertIn(safeguard, investigation)

    def test_screenshots_are_beside_matching_actions_not_an_end_gallery(self):
        agents = (ROOT / "lab-guide" / MODULES[5]).read_text(encoding="utf-8")
        sections = (
            ("## 1. Configure Analytics", "## 2. Configure Relationship",
             ("agent-new-item.png", "analytics-instructions.png")),
            ("## 2. Configure Relationship", "## 3. Test in Fabric, then publish",
             ("agent-select-ontology.png", "relationship-source-and-instructions.png")),
            ("### Try Analytics: four questions", "### Try Relationship: investigate one claim",
             ("analytics-test-and-dax.png",)),
            ("### Publish both data agents", "## You should see",
             ("publish-data-agent.png",)),
        )
        for start, end, images in sections:
            section = agents.split(start)[1].split(end)[0]
            for image in images:
                with self.subTest(section=start, image=image):
                    self.assertIn(image, section)
        self.assertNotIn("### Source screenshots:", agents)
        self.assertIn("Also publish to Microsoft Copilot", agents)
        self.assertIn("separate option **off**", agents)
        studio = (ROOT / "lab-guide" / MODULES[6]).read_text(encoding="utf-8")
        tools = studio.split("## 2.")[1].split("## 3.")[0]
        self.assertIn("studio-fabric-data-mcp.png", tools)
        self.assertIn("studio-fabric-data-agent-tools.png", tools)

    def test_customer_path_keeps_licensing_in_readiness_and_uses_checkpoints(self):
        readiness = (ROOT / "lab-guide" / MODULES[0]).read_text(encoding="utf-8")
        for source in (
            "data-agent-microsoft-copilot-studio-tool#prerequisites",
            "cowork-overview#prerequisites",
            "billing-credit-overview",
        ):
            self.assertIn("https://learn.microsoft.com/", readiness)
            self.assertIn(source, readiness)
        pages = [ROOT / "README.md", ROOT / "GETTING_STARTED.md"]
        pages += [ROOT / "lab-guide" / name for name in MODULES]
        for page in pages:
            with self.subTest(page=page.relative_to(ROOT)):
                text = page.read_text(encoding="utf-8")
                self.assertNotRegex(text, r"(?i)deployment candidate|not yet.*verified|not a tested teardown")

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
