#!/usr/bin/env python3

from __future__ import annotations

import csv
from pathlib import Path
import xml.etree.ElementTree as ET


NS = "http://www.opengroup.org/xsd/archimate/3.0/"
XSI = "http://www.w3.org/2001/XMLSchema-instance"
XML = "http://www.w3.org/XML/1998/namespace"
LANG = "cs"

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ELEMENTS_CSV = DOCS / "drs-archimate-elements.csv"
RELATIONS_CSV = DOCS / "drs-archimate-relations.csv"
OUTPUT_XML = DOCS / "drs-archimate-exchange.xml"

RELATION_TYPE_MAP = {
    "assignment": "Assignment",
    "realization": "Realization",
    "serving": "Serving",
    "access": "Access",
    "association": "Association",
    "composition": "Composition",
}


def qname(namespace: str, name: str) -> str:
    return f"{{{namespace}}}{name}"


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def add_lang_text(parent: ET.Element, tag: str, text: str) -> None:
    if not text:
        return
    child = ET.SubElement(parent, qname(NS, tag))
    child.set(qname(XML, "lang"), LANG)
    child.text = text


def infer_access_type(description: str) -> str:
    text = description.lower()
    if any(token in text for token in ("spravuje", "drzi")):
        return "ReadWrite"
    if any(token in text for token in ("zapisuje", "uklada", "vytvari")):
        return "Write"
    return "Read"


def row_layout(
    ids: list[str],
    *,
    start_x: int,
    start_y: int,
    width: int,
    height: int,
    gap_x: int,
    gap_y: int = 0,
    columns: int | None = None,
) -> dict[str, tuple[int, int, int, int]]:
    layout: dict[str, tuple[int, int, int, int]] = {}
    columns = columns or len(ids)
    for index, item_id in enumerate(ids):
        row = index // columns
        column = index % columns
        x = start_x + column * (width + gap_x)
        y = start_y + row * (height + gap_y)
        layout[item_id] = (x, y, width, height)
    return layout


VIEW_LAYOUTS = [
    {
        "id": "business-context",
        "name": "Business Context View",
        "documentation": "Simplified business roles, services and functions of the DRS operating model.",
        "nodes": {
            **row_layout(
                ["BA1", "BR1", "BR3", "BR4"],
                start_x=70,
                start_y=40,
                width=260,
                height=70,
                gap_x=25,
                gap_y=25,
                columns=2,
            ),
            **row_layout(
                ["BS1", "BS2", "BS3", "BS4"],
                start_x=70,
                start_y=220,
                width=260,
                height=70,
                gap_x=25,
                columns=2,
                gap_y=20,
            ),
            **row_layout(
                ["BF1", "BF2", "BF3", "BF4"],
                start_x=70,
                start_y=400,
                width=260,
                height=70,
                gap_x=25,
                columns=2,
                gap_y=20,
            ),
        },
        "relations": [f"R{index}" for index in range(1, 14)],
    },
    {
        "id": "application-cooperation",
        "name": "Application Cooperation View",
        "documentation": "Simplified business-to-application traceability in the DRS core.",
        "nodes": {
            **row_layout(
                ["BS1", "BS2", "BS3", "BS4"],
                start_x=50,
                start_y=30,
                width=240,
                height=70,
                gap_x=25,
                columns=2,
                gap_y=18,
            ),
            **row_layout(
                ["AS1", "AS2", "AS3"],
                start_x=60,
                start_y=210,
                width=250,
                height=70,
                gap_x=25,
                gap_y=20,
                columns=3,
            ),
            **row_layout(
                ["AC1", "AC3", "AC5", "AC7", "AC10", "AC11", "AC14"],
                start_x=40,
                start_y=370,
                width=230,
                height=70,
                gap_x=20,
                gap_y=22,
                columns=3,
            ),
        },
        "relations": [f"R{index}" for index in range(14, 26)],
    },
    {
        "id": "data-and-information",
        "name": "Data and Information View",
        "documentation": "Simplified application access to operational, historical and configuration data objects.",
        "nodes": {
            **row_layout(
                ["AC1", "AC3", "AC5", "AC7", "AC10", "AC11", "AC14"],
                start_x=50,
                start_y=40,
                width=250,
                height=70,
                gap_x=24,
                gap_y=18,
                columns=2,
            ),
            **row_layout(
                ["DO1", "DO2", "DO3", "DO4", "DO5"],
                start_x=720,
                start_y=40,
                width=260,
                height=70,
                gap_x=24,
                gap_y=18,
                columns=1,
            ),
        },
        "relations": [f"R{index}" for index in range(26, 37)],
    },
    {
        "id": "technology-deployment",
        "name": "Technology and Deployment View",
        "documentation": "Simplified dual-site infrastructure, platform services and application-to-technology mapping.",
        "nodes": {
            **row_layout(
                ["TN1", "TN2", "TN3"],
                start_x=40,
                start_y=30,
                width=300,
                height=80,
                gap_x=35,
            ),
            **row_layout(
                ["TN6", "TN7", "TN8"],
                start_x=80,
                start_y=170,
                width=280,
                height=70,
                gap_x=30,
            ),
            **row_layout(
                ["TS1", "TS3", "TS4"],
                start_x=120,
                start_y=310,
                width=250,
                height=70,
                gap_x=30,
            ),
            **row_layout(
                ["AC1", "AC3", "AC5", "AC7", "AC10", "AC11", "AC14"],
                start_x=40,
                start_y=470,
                width=220,
                height=70,
                gap_x=18,
                gap_y=18,
                columns=3,
            ),
        },
        "relations": [f"R{index}" for index in range(37, 55)],
    },
]


def build_model() -> ET.ElementTree:
    ET.register_namespace("", NS)
    ET.register_namespace("xsi", XSI)

    elements = load_csv(ELEMENTS_CSV)
    relationships = load_csv(RELATIONS_CSV)
    element_by_id = {row["id"]: row for row in elements}
    relationship_by_id = {row["id"]: row for row in relationships}

    model = ET.Element(
        qname(NS, "model"),
        {
            "identifier": "id-drs-energy-dispatch-model",
            "version": "3.0",
            qname(XSI, "schemaLocation"): (
                f"{NS} {NS}archimate3_Diagram.xsd"
            ),
        },
    )

    add_lang_text(model, "name", "DRS High-Level Architecture")
    add_lang_text(
        model,
        "documentation",
        (
            "High-level ArchiMate model of an energy dispatch control system "
            "for a critical infrastructure operator."
        ),
    )

    elements_el = ET.SubElement(model, qname(NS, "elements"))
    for row in elements:
        element_el = ET.SubElement(
            elements_el,
            qname(NS, "element"),
            {
                "identifier": row["id"],
                qname(XSI, "type"): row["type"],
            },
        )
        add_lang_text(element_el, "name", row["name"])
        add_lang_text(element_el, "documentation", row["description"])

    relationships_el = ET.SubElement(model, qname(NS, "relationships"))
    for row in relationships:
        attrs = {
            "identifier": row["id"],
            "source": row["source"],
            "target": row["target"],
            qname(XSI, "type"): RELATION_TYPE_MAP[row["type"]],
        }
        if row["type"] == "access":
            attrs["accessType"] = infer_access_type(row["description"])
        relationship_el = ET.SubElement(
            relationships_el,
            qname(NS, "relationship"),
            attrs,
        )
        add_lang_text(relationship_el, "documentation", row["description"])

    views_el = ET.SubElement(model, qname(NS, "views"))
    diagrams_el = ET.SubElement(views_el, qname(NS, "diagrams"))

    for view in VIEW_LAYOUTS:
        view_el = ET.SubElement(
            diagrams_el,
            qname(NS, "view"),
            {
                "identifier": f"id-view-{view['id']}",
                qname(XSI, "type"): "Diagram",
            },
        )
        add_lang_text(view_el, "name", view["name"])
        add_lang_text(view_el, "documentation", view["documentation"])

        node_ids: dict[str, str] = {}
        for element_id, (x, y, w, h) in view["nodes"].items():
            if element_id not in element_by_id:
                raise KeyError(f"Unknown element in view {view['id']}: {element_id}")
            node_id = f"id-node-{view['id']}-{element_id}"
            node_ids[element_id] = node_id
            ET.SubElement(
                view_el,
                qname(NS, "node"),
                {
                    "identifier": node_id,
                    "elementRef": element_id,
                    qname(XSI, "type"): "Element",
                    "x": str(x),
                    "y": str(y),
                    "w": str(w),
                    "h": str(h),
                },
            )

        for relationship_id in view["relations"]:
            relationship = relationship_by_id[relationship_id]
            source = relationship["source"]
            target = relationship["target"]
            if source not in node_ids or target not in node_ids:
                continue
            ET.SubElement(
                view_el,
                qname(NS, "connection"),
                {
                    "identifier": f"id-conn-{view['id']}-{relationship_id}",
                    "relationshipRef": relationship_id,
                    qname(XSI, "type"): "Relationship",
                    "source": node_ids[source],
                    "target": node_ids[target],
                },
            )

    return ET.ElementTree(model)


def main() -> None:
    tree = build_model()
    if hasattr(ET, "indent"):
        ET.indent(tree, space="  ")
    tree.write(OUTPUT_XML, encoding="utf-8", xml_declaration=True)
    print(f"Generated {OUTPUT_XML}")


if __name__ == "__main__":
    main()
