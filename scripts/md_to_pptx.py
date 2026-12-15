"""Convert a structured Markdown slide deck (separated by ---) into an editable widescreen .pptx file."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

NAVY = RGBColor(0x0F, 0x17, 0x2A)
BLUE = RGBColor(0x1D, 0x4E, 0xD8)
SLATE = RGBColor(0x33, 0x41, 0x55)
MUTED = RGBColor(0x64, 0x74, 0x8B)
LIGHT_BG = RGBColor(0xF8, 0xFA, 0xFC)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
TABLE_HEADER_BG = RGBColor(0xE2, 0xE8, 0xF0)

LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")


def _clean_md(text: str) -> str:
    text = LINK_RE.sub(r"\1 (\2)", text)
    text = BOLD_RE.sub(r"\1", text)
    return text.replace("`", "").strip()


def _parse_slides(md_text: str) -> list[dict]:
    raw_slides = re.split(r"\n\s*---\s*\n", md_text.strip())
    slides: list[dict] = []

    for raw in raw_slides:
        lines = [line.rstrip() for line in raw.splitlines() if line.strip()]
        if not lines:
            continue
        slide = {
            "is_title": False,
            "title": "",
            "subtitle": "",
            "bullets": [],
            "table": [],
            "notes": [],
        }
        for line in lines:
            stripped = line.strip()
            if stripped.startswith("# ") and not slide["title"]:
                slide["is_title"] = True
                slide["title"] = _clean_md(stripped[2:])
            elif stripped.startswith("## ") and not slide["title"]:
                slide["title"] = _clean_md(stripped[3:])
            elif stripped.startswith("### ") and slide["is_title"] and not slide["subtitle"]:
                slide["subtitle"] = _clean_md(stripped[4:])
            elif stripped.startswith(">"):
                note = stripped.lstrip(">").strip()
                note = re.sub(r"^(Speaker\s*Notes?|Notes?)\s*:\s*", "", note, flags=re.I)
                slide["notes"].append(_clean_md(note))
            elif stripped.startswith("|") and stripped.endswith("|"):
                cells = [_clean_md(c) for c in stripped.strip("|").split("|")]
                if not all(re.fullmatch(r"[:\-\s]+", c) for c in cells):
                    slide["table"].append(cells)
            elif re.match(r"^[-*•]\s+", stripped):
                slide["bullets"].append(_clean_md(re.sub(r"^[-*•]\s+", "", stripped)))
            elif re.match(r"^\d+\.\s+", stripped):
                slide["bullets"].append(_clean_md(stripped))
            elif slide["is_title"] and not slide["subtitle"]:
                slide["subtitle"] = _clean_md(stripped)
            else:
                slide["bullets"].append(_clean_md(stripped))
        slides.append(slide)
    return slides


def _add_title_slide(prs: Presentation, data: dict) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = NAVY
    bg.line.fill.background()

    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(2.1), Inches(1.2), Inches(0.08))
    accent.fill.solid()
    accent.fill.fore_color.rgb = BLUE
    accent.line.fill.background()

    box = slide.shapes.add_textbox(Inches(0.8), Inches(2.35), Inches(11.7), Inches(2.2))
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = data["title"] or "Research Presentation"
    p.font.size = Pt(38)
    p.font.bold = True
    p.font.color.rgb = WHITE

    sub_lines = [data["subtitle"]] if data["subtitle"] else []
    sub_lines.extend(data["bullets"][:3])
    if sub_lines:
        sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(4.5), Inches(11.7), Inches(1.8))
        stf = sub_box.text_frame
        stf.word_wrap = True
        for idx, line in enumerate(sub_lines):
            sp = stf.paragraphs[0] if idx == 0 else stf.add_paragraph()
            sp.text = line
            sp.font.size = Pt(18)
            sp.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)
            sp.space_after = Pt(6)

    if data["notes"]:
        slide.notes_slide.notes_text_frame.text = "\n".join(data["notes"])


def _add_content_slide(prs: Presentation, data: dict, page_num: int, total: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.15))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    title_box = slide.shapes.add_textbox(Inches(0.65), Inches(0.22), Inches(12.0), Inches(0.75))
    ttf = title_box.text_frame
    ttf.word_wrap = True
    tp = ttf.paragraphs[0]
    tp.text = data["title"] or f"Slide {page_num}"
    tp.font.size = Pt(26)
    tp.font.bold = True
    tp.font.color.rgb = WHITE

    top_cursor = Inches(1.45)

    if data["bullets"]:
        height = Inches(2.5) if data["table"] else Inches(5.3)
        body = slide.shapes.add_textbox(Inches(0.75), top_cursor, Inches(11.8), height)
        btf = body.text_frame
        btf.word_wrap = True
        for idx, item in enumerate(data["bullets"]):
            p = btf.paragraphs[0] if idx == 0 else btf.add_paragraph()
            p.text = f"•  {item}"
            p.font.size = Pt(18 if not data["table"] else 15)
            p.font.color.rgb = SLATE
            p.space_after = Pt(10 if not data["table"] else 6)
        top_cursor = Inches(4.0)

    if data["table"]:
        rows = len(data["table"])
        cols = max(len(r) for r in data["table"])
        tbl_height = min(Inches(3.0 if data["bullets"] else 5.1), Inches(0.55 * rows))
        shape = slide.shapes.add_table(rows, cols, Inches(0.75), top_cursor, Inches(11.8), tbl_height)
        table = shape.table
        for r_idx, row in enumerate(data["table"]):
            for c_idx in range(cols):
                cell = table.cell(r_idx, c_idx)
                cell.text = row[c_idx] if c_idx < len(row) else ""
                if r_idx == 0:
                    cell.fill.solid()
                    cell.fill.fore_color.rgb = TABLE_HEADER_BG
                elif r_idx % 2 == 1:
                    cell.fill.solid()
                    cell.fill.fore_color.rgb = LIGHT_BG
                for para in cell.text_frame.paragraphs:
                    para.font.size = Pt(13)
                    para.font.bold = r_idx == 0
                    para.font.color.rgb = NAVY if r_idx == 0 else SLATE

    footer = slide.shapes.add_textbox(Inches(11.5), Inches(6.95), Inches(1.2), Inches(0.35))
    fp = footer.text_frame.paragraphs[0]
    fp.text = f"{page_num} / {total}"
    fp.alignment = PP_ALIGN.RIGHT
    fp.font.size = Pt(11)
    fp.font.color.rgb = MUTED

    if data["notes"]:
        slide.notes_slide.notes_text_frame.text = "\n".join(data["notes"])


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert a Markdown slide deck to an editable .pptx file.")
    parser.add_argument("input_md", type=Path, help="Input Markdown slides file (slides separated by ---).")
    parser.add_argument("output_pptx", type=Path, nargs="?", default=None, help="Output .pptx path.")
    args = parser.parse_args()

    if not args.input_md.exists():
        print(f"ERROR: Input file not found: {args.input_md}", file=sys.stderr)
        return 1

    out_path = args.output_pptx or args.input_md.with_suffix(".pptx")
    slides = _parse_slides(args.input_md.read_text(encoding="utf-8"))
    if not slides:
        print("ERROR: No slides parsed from input Markdown.", file=sys.stderr)
        return 1

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    total = len(slides)
    for idx, data in enumerate(slides, start=1):
        if idx == 1 and data["is_title"]:
            _add_title_slide(prs, data)
        else:
            _add_content_slide(prs, data, idx, total)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out_path))
    print(f"Created editable presentation: {out_path} ({total} slides)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
