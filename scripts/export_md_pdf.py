from __future__ import annotations

import sys
from pathlib import Path

import markdown
from bs4 import BeautifulSoup, NavigableString, Tag
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    HRFlowable,
    Image,
    ListFlowable,
    ListItem,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
)


def image_path_for(src: str, md_path: Path) -> Path:
    if src.endswith(".svg"):
        jpg_candidate = (
            md_path.parent / "cad" / "cadquery" / "jpg" / f"{Path(src).name}.jpg"
        ).resolve()
        if jpg_candidate.exists():
            return jpg_candidate
    raw = (md_path.parent / src).resolve()
    if raw.exists():
        return raw
    return raw


def inline_html(node: Tag) -> str:
    parts: list[str] = []
    for child in node.children:
        if isinstance(child, NavigableString):
            parts.append(str(child))
        elif isinstance(child, Tag):
            inner = inline_html(child)
            if child.name in {"strong", "b"}:
                parts.append(f"<b>{inner}</b>")
            elif child.name in {"em", "i"}:
                parts.append(f"<i>{inner}</i>")
            elif child.name == "code":
                parts.append(f"<font face='Courier'>{inner}</font>")
            elif child.name == "a":
                parts.append(inner)
            else:
                parts.append(inner)
    return "".join(parts)


def make_styles():
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="Body2",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=10.5,
            leading=14,
            spaceAfter=8,
        )
    )
    styles.add(
        ParagraphStyle(
            name="H1b",
            parent=styles["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=20,
            leading=24,
            spaceBefore=10,
            spaceAfter=10,
            textColor=colors.HexColor("#111111"),
            alignment=TA_LEFT,
        )
    )
    styles.add(
        ParagraphStyle(
            name="H2b",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=15,
            leading=19,
            spaceBefore=12,
            spaceAfter=8,
            textColor=colors.HexColor("#111111"),
        )
    )
    styles.add(
        ParagraphStyle(
            name="H3b",
            parent=styles["Heading3"],
            fontName="Helvetica-Bold",
            fontSize=12,
            leading=15,
            spaceBefore=10,
            spaceAfter=6,
            textColor=colors.HexColor("#111111"),
        )
    )
    styles.add(
        ParagraphStyle(
            name="CodeBlock",
            fontName="Courier",
            fontSize=8.5,
            leading=10.5,
            leftIndent=10,
            rightIndent=10,
            spaceBefore=6,
            spaceAfter=8,
            backColor=colors.HexColor("#f3f5f7"),
            borderPadding=6,
        )
    )
    return styles


def build_story(md_path: Path):
    html = markdown.markdown(
        md_path.read_text(encoding="utf-8"),
        extensions=["fenced_code", "tables", "sane_lists"],
    )
    soup = BeautifulSoup(html, "html.parser")
    styles = make_styles()
    story = []

    for node in soup.children:
        if not isinstance(node, Tag):
            continue
        if node.name == "h1":
            story.append(Paragraph(inline_html(node), styles["H1b"]))
        elif node.name == "h2":
            story.append(Paragraph(inline_html(node), styles["H2b"]))
        elif node.name == "h3":
            story.append(Paragraph(inline_html(node), styles["H3b"]))
        elif node.name == "p":
            img = node.find("img")
            if img and img.get("src"):
                path = image_path_for(img["src"], md_path)
                if path.exists():
                    flow = Image(str(path))
                    max_width = 7.0 * inch
                    max_height = 8.5 * inch
                    flow._restrictSize(max_width, max_height)
                    story.append(flow)
                    if img.get("alt"):
                        story.append(Paragraph(img["alt"], styles["Body2"]))
                    story.append(Spacer(1, 0.12 * inch))
                continue
            text = inline_html(node).strip()
            if text:
                story.append(Paragraph(text.replace("\n", "<br/>"), styles["Body2"]))
        elif node.name in {"ul", "ol"}:
            items = []
            for li in node.find_all("li", recursive=False):
                items.append(ListItem(Paragraph(inline_html(li), styles["Body2"])))
            bullet = "bullet" if node.name == "ul" else "1"
            story.append(ListFlowable(items, bulletType=bullet, leftIndent=18))
            story.append(Spacer(1, 0.06 * inch))
        elif node.name == "pre":
            story.append(Preformatted(node.get_text(), styles["CodeBlock"]))
        elif node.name == "hr":
            story.append(
                HRFlowable(
                    width="100%",
                    thickness=1,
                    color=colors.HexColor("#cfd4d9"),
                    spaceBefore=8,
                    spaceAfter=8,
                )
            )

    return story


def main() -> int:
    if len(sys.argv) != 3:
        print("usage: export_md_pdf.py input.md output.pdf")
        return 2

    md_path = Path(sys.argv[1]).resolve()
    pdf_path = Path(sys.argv[2]).resolve()

    story = build_story(md_path)
    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=letter,
        leftMargin=0.6 * inch,
        rightMargin=0.6 * inch,
        topMargin=0.6 * inch,
        bottomMargin=0.6 * inch,
        title=md_path.stem,
    )
    doc.build(story)
    print(pdf_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
