"""Build the VQCC 0.5 manuscript and PDF, preserving the 0.4 source."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re

import pymupdf as fitz
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "v04/paper.md"
COLORS = {"ink": "#23374A", "navy": "#112B42", "teal": "#006E69", "pale": "#E7F4F1"}


def build():
    # Keep a complete editable manuscript in v05. The old manuscript is read-only.
    parent = SOURCE.read_text()
    body = parent.replace("Versie 0.4 bouwt", "Versie 0.5 bouwt", 1)
    body = body.replace(
        "De bewerkbare hoofdtekst staat in paper.md. render.py maakt de PDF. check.py controleert de bewijsstukken vanuit de projectmap. cluster.py berekent onafhankelijke capaciteitsgrenzen zonder wedstrijddata. De controles reproduceren de afleidingen in dit document, niet de publieke scoreomgeving van Kaggle.",
        "De bewerkbare hoofdtekst staat in paper/v05/paper.md; build.py bouwt de PDF. De eerdere versie blijft een bronsnapshot. De nieuwe analyse, controles en hashrapporten staan onder analysis/circuit_reuse_20261218. cluster.py berekent capaciteitsgrenzen zonder wedstrijddata. De oorspronkelijke dossiercontrole vraagt de apart verkregen ouderarchieven. Geen van deze controles reproduceert de verborgen scoreomgeving van Kaggle.",
    )
    body += "\n---\n" + (HERE / "addendum.md").read_text()
    (HERE / "paper.md").write_text(body)
    font_candidates = {
        "body": ("/System/Library/Fonts/Supplemental/Georgia.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"),
        "sans": ("/System/Library/Fonts/Supplemental/Arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
        "bold": ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
    }
    fonts = {}
    for alias, candidates in font_candidates.items():
        path = next((Path(p) for p in candidates if Path(p).is_file()), None)
        if path is None:
            raise FileNotFoundError(f"Install Georgia/Arial on macOS or DejaVu on Linux: {alias}")
        pdfmetrics.registerFont(TTFont(alias, str(path)))
        fonts[alias] = path.name
    canvas = Canvas(str(HERE / "VQCC_v05.pdf"), pagesize=A4)
    canvas.setTitle("Verifieerbare quantumcompilatie | VQCC 0.5")
    canvas.setAuthor("MOLGANG / Quantum compilation research")
    pages = body.strip().split("\n---\n")
    page_end_y = []

    def rect(x, y, width, height, color):
        canvas.setFillColor(HexColor(color))
        canvas.rect(x, y, width, height, stroke=0, fill=1)

    def label(x, y, text, font="sans", size=10, color=COLORS["ink"]):
        canvas.setFont(font, size)
        canvas.setFillColor(HexColor(color))
        canvas.drawString(x, y, text)

    for number, page in enumerate(pages, 1):
        lines = page.strip().splitlines()
        title = lines.pop(0).removeprefix("# ")
        canvas.bookmarkPage(str(number))
        canvas.addOutlineEntry(title, str(number))
        label(54, 800, "MOLGANG PHYSICS    /    QUANTUM COMPILATION                         ONDERZOEKSPAPER 0.5",
              "bold", 8.6, COLORS["teal"])
        y = 754
        for line in simpleSplit(title, "bold", 22, 487):
            label(54, y, line, "bold", 22, COLORS["navy"])
            y -= 27
        y -= 7

        def paragraph(text, font="body", size=11.2, leading=16.8):
            nonlocal y
            for row in simpleSplit(text, font, size, 487):
                label(54, y, row, font, size)
                y -= leading
            y -= 7

        for line in lines:
            if not line:
                continue
            if line.startswith("## "):
                y -= 5
                for row in simpleSplit(line[3:], "bold", 13, 487):
                    label(54, y, row, "bold", 13, COLORS["teal"])
                    y -= 20
            elif line.startswith("> "):
                wrapped = simpleSplit(line[2:], "bold", 10.5, 463)
                height = 16 * len(wrapped) + 12
                rect(54, y - height + 18, 487, height, COLORS["pale"])
                for row in wrapped:
                    label(66, y, row, "bold", 10.5, COLORS["navy"])
                    y -= 16
                y -= 16
            elif line.startswith("|"):
                header = line.startswith("||")
                values = line.strip("|").split("|")
                width = 487 / len(values)
                wrapped = [simpleSplit(v, "bold" if header else "sans", 9.2, width - 12) for v in values]
                height = max(map(len, wrapped)) * 12 + 9
                rect(54, y - height + 14, 487, height, COLORS["navy"] if header else "#F1F5F7")
                for col, rows in enumerate(wrapped):
                    for j, row in enumerate(rows):
                        label(60 + width * col, y - 12 * j, row, "bold" if header else "sans", 9.2,
                              "#FFFFFF" if header else COLORS["ink"])
                y -= height + 1
            elif line.startswith("! "):
                y -= 4
                paragraph(line[2:], "sans", 9.3, 12.5)
            elif (match := re.fullmatch(r"\[(.+)\]\((https[^ ]+)\)", line)):
                text, url = match.groups()
                for row in simpleSplit(text, "bold", 9, 487):
                    label(54, y, row, "bold", 9, COLORS["teal"])
                    canvas.linkURL(url, (54, y - 2, 541, y + 11))
                    y -= 15
                y -= 2
            elif line == "FIG":
                for i, value in enumerate((33.62516, 33.96685, 35.12643, 37.13531)):
                    label(54, y, ("Referentie", "Eerste stap", "Combinatie", "Ambitie")[i], "bold", 10)
                    rect(145, y - 2, 75 * (value - 33), 11, COLORS["teal"] if i == 0 else "#709CB0")
                    label(466, y, f"{value:.5f}".replace(".", ","), "bold", 10)
                    y -= 20
                rect(145 + 75 * 3.81243, y + 13, 1.3, 80, "#B4512F")
                y -= 4
            else:
                paragraph(line)
        assert y > 55, (number, title, y)
        page_end_y.append(round(y, 2))
        label(54, 30, "18 DEC 2026    /    ONDERZOEKSTEKST    /    GEEN PEERREVIEW", "sans", 8, COLORS["teal"])
        label(490, 30, f"{number:02} / {len(pages):02}", "bold", 9, COLORS["navy"])
        canvas.showPage()
    canvas.save()
    pdf = fitz.open(HERE / "VQCC_v05.pdf")
    assert len(pdf) == len(pages)
    render_dir = HERE / "qa"
    render_dir.mkdir(exist_ok=True)
    for i, page in enumerate(pdf):
        assert "\ufffd" not in page.get_text()
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line["spans"]:
                    assert span["bbox"][2] < 550, (i + 1, span["text"], span["bbox"])
        page.get_pixmap(matrix=fitz.Matrix(1, 1)).save(render_dir / f"page-{i+1:02}.png")
    manifest = {
        "version": "0.5", "date": "2026-12-18", "pages": len(pdf),
        "parent_v04_text_sha256": hashlib.sha256(parent.encode()).hexdigest(),
        "paper_sha256": hashlib.sha256(body.encode()).hexdigest(),
        "pdf_sha256": hashlib.sha256((HERE / "VQCC_v05.pdf").read_bytes()).hexdigest(),
        "page_end_y": page_end_y, "new_appendices": ["C", "D", "D2", "E", "F", "G"], "fonts": fonts,
    }
    (HERE / "build_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    build()
