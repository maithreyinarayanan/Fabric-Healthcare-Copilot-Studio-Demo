"""Render matching SVG and editable Excalidraw architecture from one layout."""

import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
DESTINATION = ROOT / "docs/images/architecture"
WIDTH, HEIGHT = 1000, 1280
INK, TEAL, BLUE = "#000000", "#107c10", "#0078d4"
PURPLE, GRAY = "#5c2d91", "#919191"


def render():
    elements = []
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" style="background:#ffffff" '
        'role="img" aria-labelledby="title description">',
        "<title id=\"title\">Healthcare evidence: data and tool access</title>",
        '<desc id="description">Required Fabric foundation: synthetic claims, '
        "Bronze/Silver/Gold, prepared semantic model and verified ontology, "
        "Analytics and Relationship data agents. Required Copilot Studio: "
        "one Healthcare Intelligence Agent uses both data agents to follow "
        "Rafael's Revenue Cycle scenario through questions, connected examples "
        "and a reviewed in-chat briefing. No second Studio agent or HTML file "
        "is required. Required Cowork: "
        "Revenue Cycle Leader with its own Fabric IQ and PowerPoint connection "
        "and a reviewed six-slide payer-meeting deck. No automatic "
        "Studio-to-Cowork handoff. Gray denotes the data foundation, blue "
        "analytics, purple relationship context, and green experiences.</desc>",
        "<defs>",
        '<marker id="arrow-blue" markerWidth="10" markerHeight="10" refX="8" '
        'refY="5" orient="auto" markerUnits="userSpaceOnUse">'
        f'<path d="M0 0 L9 5 L0 10Z" fill="{BLUE}"/></marker>',
        '<marker id="arrow-teal" markerWidth="10" markerHeight="10" refX="8" '
        'refY="5" orient="auto" markerUnits="userSpaceOnUse">'
        f'<path d="M0 0 L9 5 L0 10Z" fill="{TEAL}"/></marker>',
        '<marker id="arrow-purple" markerWidth="10" markerHeight="10" refX="8" '
        'refY="5" orient="auto" markerUnits="userSpaceOnUse">'
        f'<path d="M0 0 L9 5 L0 10Z" fill="{PURPLE}"/></marker>',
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

    def text(x, y, content, size=24):
        lines = content.split("\n")
        item = base("text", x, y, max(len(line) for line in lines) * size * .57,
                    len(lines) * size * 2.5, INK)
        item.update({
            "text": content, "originalText": content, "fontSize": size,
            "fontFamily": 2, "textAlign": "left", "verticalAlign": "top",
            "containerId": None, "lineHeight": 1.35, "autoResize": True,
        })
        svg.append(
            f'<text x="{x}" y="{y + size}" font-family="Segoe UI,Arial,sans-serif" '
            f'font-size="{size}" fill="{INK}">'
        )
        for i, line in enumerate(lines):
            svg.append(f'<tspan x="{x}" dy="{0 if i == 0 else size * 1.35}">{escape(line)}</tspan>')
        svg.append("</text>")

    def arrow(x, y, points, color=BLUE, marker="arrow-blue"):
        width = max(p[0] for p in points) - min(p[0] for p in points)
        height = max(p[1] for p in points) - min(p[1] for p in points)
        item = base("arrow", x, y, width, height, color)
        item.update({
            "points": points, "lastCommittedPoint": None,
            "startBinding": None, "endBinding": None, "startArrowhead": None,
            "endArrowhead": "arrow", "elbowed": False,
        })
        path = f"M{x} {y}" + "".join(f" L{x + dx} {y + dy}" for dx, dy in points[1:])
        svg.append(
            f'<path d="{path}" fill="none" stroke="{color}" '
            f'stroke-width="2" marker-end="url(#{marker})"/>'
        )

    text(60, 25, "From claims to a payer conversation", 36)
    text(60, 78, "Gray: data | Blue: analytics | Purple: relationships | Green: experiences", 22)

    box(160, 140, 680, 90, "#f3f2f1", GRAY)
    text(185, 153, "Synthetic CSV > Bronze > Silver > Gold", 28)
    text(185, 192, "Generator, then pipeline-managed notebooks", 24)
    arrow(500, 230, [[0, 0], [0, 25], [-230, 25], [-230, 50]])
    arrow(500, 255, [[0, 0], [230, 0], [230, 25]], PURPLE, "arrow-purple")

    box(60, 280, 420, 105, "#cfe4fa", BLUE)
    box(520, 280, 420, 105, "#e8daef", PURPLE)
    text(80, 292, "Semantic model", 28)
    text(80, 337, "Measures + saved Prep for AI", 24)
    text(540, 292, "Bound ontology", 28)
    text(540, 337, "Entities + supported paths", 24)
    arrow(270, 385, [[0, 0], [0, 45]])
    arrow(730, 385, [[0, 0], [0, 45]], PURPLE, "arrow-purple")

    box(60, 430, 420, 100, "#cfe4fa", BLUE)
    box(520, 430, 420, 100, "#e8daef", PURPLE)
    text(80, 442, "Analytics data agent", 28)
    text(80, 485, "Create yours: model only", 24)
    text(540, 442, "Relationship data agent", 28)
    text(540, 485, "Create yours: ontology only", 24)
    box(160, 620, 680, 230, "#dff6dd", TEAL)
    text(185, 637, "COPILOT STUDIO / one Healthcare agent", 24)
    text(185, 682, "Healthcare Intelligence Agent", 30)
    text(185, 734, "Revenue Cycle is the scenario, not another agent.", 24)
    text(185, 786, "Questions > evidence > reviewed in-chat briefing", 24)
    arrow(270, 530, [[0, 0], [0, 90]])
    arrow(730, 530, [[0, 0], [0, 90]], PURPLE, "arrow-purple")

    # Cowork reads through its own authorized connection, not through Studio.
    arrow(60, 480, [[0, 0], [-35, 0], [-35, 575], [100, 575]], TEAL, "arrow-teal")
    text(160, 932, "Separate authorized Fabric IQ + PowerPoint connection", 24)
    box(160, 990, 780, 140, "#dff6dd", TEAL)
    text(185, 1007, "COWORK / Revenue Cycle Leader", 28)
    text(185, 1054, "Reviewed six-slide payer-meeting deck", 26)
    text(60, 1170, "No automatic Studio-to-Cowork handoff or permission transfer.", 24)
    text(60, 1214, "Synthetic data only. Review the briefing and deck, then clean up.", 24)

    svg.append("</svg>")
    drawing = {
        "type": "excalidraw", "version": 2, "source": "https://aka.ms/excalidraw",
        "elements": elements,
        "appState": {"viewBackgroundColor": "#ffffff", "gridSize": None},
        "files": {},
    }
    return "\n".join(svg) + "\n", json.dumps(drawing, indent=2) + "\n"


if __name__ == "__main__":
    image, source = render()
    (DESTINATION / "healthcare-learning-path.svg").write_text(image, encoding="utf-8")
    (DESTINATION / "healthcare-learning-path.excalidraw").write_text(source, encoding="utf-8")
