"""Render matching SVG and editable Excalidraw architecture from one layout."""

import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
DESTINATION = ROOT / "docs/images/architecture"
WIDTH, HEIGHT = 1440, 900
INK, MUTED, TEAL, BLUE = "#132d35", "#50656b", "#006a62", "#2052b7"


def render():
    elements = []
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="title description">',
        "<title id=\"title\">Revenue Cycle: claims to a payer conversation</title>",
        '<desc id="description">Required Fabric foundation: synthetic claims, '
        "Bronze/Silver/Gold, prepared semantic model and verified ontology, "
        "Analytics and Relationship specialists. Required Copilot Studio: "
        "two-specialist orchestration plus a separate Analytics-only Revenue "
        "Cycle Briefing Agent and reviewed HTML scorecard. Required Cowork: "
        "Revenue Cycle Leader with its own Fabric IQ and PowerPoint connection "
        "and a reviewed six-slide payer-meeting deck. No automatic "
        "Studio-to-Cowork handoff. Illustration, not deployment evidence.</desc>",
        "<defs>",
        '<marker id="arrow-blue" markerWidth="10" markerHeight="10" refX="8" '
        'refY="5" orient="auto" markerUnits="userSpaceOnUse">'
        f'<path d="M0 0 L9 5 L0 10Z" fill="{BLUE}"/></marker>',
        '<marker id="arrow-teal" markerWidth="10" markerHeight="10" refX="8" '
        'refY="5" orient="auto" markerUnits="userSpaceOnUse">'
        f'<path d="M0 0 L9 5 L0 10Z" fill="{TEAL}"/></marker>',
        "</defs>",
    ]

    def base(kind, x, y, width, height, color, background="transparent"):
        index = len(elements) + 1
        item = {
            "id": f"revenue-cycle-{index}", "type": kind, "x": x, "y": y,
            "width": width, "height": height, "angle": 0, "strokeColor": color,
            "backgroundColor": background, "fillStyle": "solid",
            "strokeWidth": 1.5, "strokeStyle": "solid", "roughness": 0,
            "opacity": 100, "groupIds": [], "frameId": None, "seed": index,
            "version": 1, "versionNonce": index, "isDeleted": False,
            "boundElements": [], "updated": 1, "link": None, "locked": False,
        }
        elements.append(item)
        return item

    def box(x, y, width, height, background, border):
        item = base("rectangle", x, y, width, height, border, background)
        item["roundness"] = {"type": 3}
        svg.append(
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="16" '
            f'fill="{background}" stroke="{border}" stroke-width="1.5"/>'
        )

    def text(x, y, content, size=20, color=INK):
        lines = content.split("\n")
        item = base("text", x, y, max(len(line) for line in lines) * size * .57,
                    len(lines) * size * 1.35, color)
        item.update({
            "text": content, "originalText": content, "fontSize": size,
            "fontFamily": 2, "textAlign": "left", "verticalAlign": "top",
            "containerId": None, "lineHeight": 1.35, "autoResize": True,
        })
        svg.append(
            f'<text x="{x}" y="{y + size}" font-family="Segoe UI,Arial,sans-serif" '
            f'font-size="{size}" fill="{color}">'
        )
        for i, line in enumerate(lines):
            svg.append(f'<tspan x="{x}" dy="{0 if i == 0 else size * 1.35}">{escape(line)}</tspan>')
        svg.append("</text>")

    def arrow(x, y, width, color, marker):
        item = base("arrow", x, y, width, 0, color)
        item.update({
            "points": [[0, 0], [width, 0]], "lastCommittedPoint": None,
            "startBinding": None, "endBinding": None, "startArrowhead": None,
            "endArrowhead": "arrow", "elbowed": False,
        })
        svg.append(
            f'<path d="M{x} {y} h{width}" fill="none" stroke="{color}" '
            f'stroke-width="2" marker-end="url(#{marker})"/>'
        )

    box(1, 1, WIDTH - 2, HEIGHT - 2, "#f5f8f6", "#d7e3e3")
    text(40, 30, "REVENUE CYCLE / REQUIRED BUILDER JOURNEY", 16, TEAL)
    text(40, 70, "From claims to a payer conversation.", 40)
    text(40, 133, "Fabric + Copilot Studio + Cowork. Both leadership experiences are required.", 22, MUTED)

    box(40, 210, 560, 490, "#ffffff", "#c5d8d1")
    text(64, 230, "01 / FABRIC EVIDENCE FOUNDATION", 19, TEAL)
    box(64, 280, 512, 76, "#eaf2ee", "#d0e1d8")
    text(84, 292, "Synthetic claims > Bronze / Silver / Gold", 21)
    text(84, 323, "Notebooks + pipelines + verified source results", 17, MUTED)
    box(64, 380, 246, 112, "#edf3ff", "#c9d8f6")
    box(330, 380, 246, 112, "#f2edf8", "#dbd0ea")
    text(82, 394, "Semantic model", 22)
    text(82, 431, "AI schema + instructions\nMeasures + denominators", 16, MUTED)
    text(348, 394, "Verified ontology", 22)
    text(348, 431, "Bound source entities\nSupported record paths", 16, MUTED)
    box(64, 518, 246, 100, "#edf3ff", "#c9d8f6")
    box(330, 518, 246, 100, "#f2edf8", "#dbd0ea")
    text(82, 534, "Analytics specialist", 21)
    text(82, 573, "Model only", 17, BLUE)
    text(348, 534, "Relationship specialist", 19)
    text(348, 573, "Ontology only", 17, "#643697")
    text(64, 648, "Publish + test under the intended user's permissions.", 17, MUTED)

    box(800, 210, 600, 282, "#edf3ff", "#b8ccef")
    text(824, 230, "02 / COPILOT STUDIO / REQUIRED", 19, BLUE)
    box(824, 280, 264, 184, "#ffffff", "#c9d8f6")
    box(1108, 280, 268, 184, "#ffffff", "#c9d8f6")
    text(844, 296, "Investigate", 26)
    text(844, 343, "Two-specialist orchestrator\nAnalytics > Relationship\nPreserve payer + filters", 17, MUTED)
    text(844, 424, "Reviewed tool evidence", 17, BLUE)
    text(1128, 296, "Create the scorecard", 22)
    text(1128, 343, "Revenue Cycle Briefing Agent\nAnalytics only\nSeparate conversation", 16, MUTED)
    text(1128, 424, "Reviewed HTML scorecard", 17, BLUE)
    arrow(600, 365, 190, BLUE, "arrow-blue")
    text(617, 304, "Published tools\nScoped access", 16, BLUE)

    box(800, 530, 600, 170, "#e5f3ed", "#b1d5c3")
    text(824, 550, "03 / COWORK / REQUIRED", 19, TEAL)
    text(824, 590, "Revenue Cycle Leader", 27)
    text(824, 634, "Own Fabric IQ + PowerPoint tools\nReviewed six-slide payer-meeting deck", 19, TEAL)
    arrow(600, 615, 190, TEAL, "arrow-teal")
    text(617, 551, "Separate authorized\nFabric IQ connection", 15, TEAL)

    box(40, 736, 1360, 118, "#112e36", "#112e36")
    text(64, 752, "REVIEW BOTH ARTIFACTS. THEN CLEAN UP OR DELIBERATELY RETAIN.", 18, "#b8efd5")
    text(64, 790, "No automatic Studio-to-Cowork handoff. Examples are not the aggregate denominator.", 20, "#ffffff")
    text(64, 823, "Optional: email sending and Teams/Microsoft 365 publication. Quality and Pharmacy remain references.", 17, "#c1d5d9")
    text(40, 869, "Synthetic data only. Architecture illustration, not deployment evidence or a claim of recovered revenue.", 16, MUTED)

    svg.append("</svg>")
    drawing = {
        "type": "excalidraw", "version": 2, "source": "https://excalidraw.com",
        "elements": elements,
        "appState": {"viewBackgroundColor": "#f5f8f6", "gridSize": None},
        "files": {},
    }
    return "\n".join(svg) + "\n", json.dumps(drawing, indent=2) + "\n"


if __name__ == "__main__":
    image, source = render()
    (DESTINATION / "healthcare-learning-path.svg").write_text(image, encoding="utf-8")
    (DESTINATION / "healthcare-learning-path.excalidraw").write_text(source, encoding="utf-8")
