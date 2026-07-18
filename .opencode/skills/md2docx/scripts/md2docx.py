#!/usr/bin/env python3
"""
md2docx — Markdown to Word (.docx) converter with Chinese document formatting.

Usage:
    python md2docx.py input.md output.docx

Converts standard Markdown to a properly formatted Chinese academic/technical report.
"""

import re
import sys
import os
from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml

# ── Constraint: preflight check (CONSTRAINTS.md §9) ─────────────
from chinese_quote_constraint import preflight_check, fix_chinese_quotes, verify_quotes

# ── Superscript mapping ──────────────────────────────────────────────
SUP_MAP = {
    '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5',
    '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁰': '0',
}
SUP_CHARS = set(SUP_MAP.keys())

def superscript_num(text):
    """Return integer from superscript string like ¹²³ → 123."""
    return int(''.join(SUP_MAP[c] for c in text))

def is_superscript(chunk):
    """Check if chunk is pure superscript digits."""
    return len(chunk) > 0 and all(c in SUP_CHARS for c in chunk)


# ── Font configuration ────────────────────────────────────────────────
BODY_FONT   = 'SimSun'     # 宋体
HEAD_FONT   = 'SimHei'     # 黑体
EN_FONT     = 'Times New Roman'

def set_font(run, cn_font=BODY_FONT, en_font=EN_FONT, size=Pt(12), bold=False, italic=False, superscript=False, position=None):
    run.font.size = size
    run.font.bold = bold
    run.font.italic = italic
    run.font.superscript = superscript
    run.font.name = en_font
    r = run._element
    rPr = r.find(qn('w:rPr'))
    if rPr is None:
        rPr = parse_xml(f'<w:rPr {nsdecls("w")}></w:rPr>')
        r.insert(0, rPr)
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = parse_xml(f'<w:rFonts {nsdecls("w")}></w:rFonts>')
        rPr.insert(0, rFonts)
    rFonts.set(qn('w:eastAsia'), cn_font)
    rFonts.set(qn('w:ascii'), en_font)
    rFonts.set(qn('w:hAnsi'), en_font)
    # Set explicit vertical position for superscript (half-points, positive = raised)
    if superscript and position is not None:
        pos_elem = rPr.find(qn('w:position'))
        if pos_elem is None:
            pos_elem = parse_xml(f'<w:position {nsdecls("w")} w:val="{position}"/>')
            rPr.append(pos_elem)
        else:
            pos_elem.set(qn('w:val'), str(position))

def set_paragraph_spacing(para, line_spacing=1.5, space_before=Pt(0), space_after=Pt(6)):
    pf = para.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = line_spacing
    pf.space_before = space_before
    pf.space_after = space_after

def set_first_line_indent(para, chars=2, font_size=Pt(12)):
    pf = para.paragraph_format
    pf.first_line_indent = font_size * chars

def add_page_number(doc):
    """Add page number footer."""
    section = doc.sections[0]
    footer = section.footer
    footer.is_linked_to_previous = False
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    set_font(run, cn_font=BODY_FONT, en_font=EN_FONT, size=Pt(9))
    # Add PAGE field
    fldChar1 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>')
    run._element.append(fldChar1)
    run2 = p.add_run()
    instrText = parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>')
    run2._element.append(instrText)
    run3 = p.add_run()
    fldChar2 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>')
    run3._element.append(fldChar2)


# ── Paragraph builder ─────────────────────────────────────────────────
def add_formatted_paragraph(doc, text, style='Normal', font_name=HEAD_FONT,
                             font_size=Pt(12), bold=False, alignment=WD_ALIGN_PARAGRAPH.JUSTIFY,
                             first_indent=True, line_spacing=1.5, space_before=Pt(0), space_after=Pt(6)):
    """Add a paragraph with text that supports **bold** and superscript."""
    p = doc.add_paragraph()
    p.alignment = alignment
    set_paragraph_spacing(p, line_spacing, space_before, space_after)
    if first_indent and alignment == WD_ALIGN_PARAGRAPH.JUSTIFY:
        set_first_line_indent(p, chars=2, font_size=font_size)
    # Parse inline formatting
    parse_inline_text(p, text, default_font=font_name, default_size=font_size, default_bold=bold)
    return p

def parse_inline_text(paragraph, text, default_font=BODY_FONT, default_size=Pt(12), default_bold=False):
    """Parse text for **bold**, superscript chars, and add runs."""
    # Replace **bold** markers
    parts = re.split(r'(\*\*[^*]+\*\*)', text)
    for part in parts:
        if part.startswith('**') and part.endswith('**'):
            content = part[2:-2]
            run = paragraph.add_run(content)
            set_font(run, cn_font=default_font, en_font=EN_FONT, size=default_size, bold=True)
        else:
            # Check for superscript chunks
            i = 0
            while i < len(part):
                # Collect superscript sequence
                j = i
                sup_buf = []
                while j < len(part) and part[j] in SUP_CHARS:
                    sup_buf.append(part[j])
                    j += 1
                if sup_buf:
                    num_str = ''.join(SUP_MAP[c] for c in sup_buf)
                    run = paragraph.add_run(num_str)
                    # Explicit position: 5 half-points (2.5pt) raised for reliable superscript placement
                    set_font(run, cn_font=default_font, en_font=EN_FONT, size=Pt(default_size.pt * 0.65), superscript=True, position=5)
                    i = j
                else:
                    # Regular character
                    run = paragraph.add_run(part[i])
                    set_font(run, cn_font=default_font, en_font=EN_FONT, size=default_size, bold=default_bold)
                    i += 1


# ── Document builder ──────────────────────────────────────────────────
def md2docx(md_path, docx_path):
    """Convert markdown file to Word document."""
    with open(md_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # CONSTRAINT: Preflight check (CONSTRAINTS.md §9.5)
    issues, is_clean = preflight_check(content, context=md_path)
    if not is_clean:
        print(f'[constraint] Preflight FAIL ({len(issues)} issue(s)):')
        for issue in issues:
            print(f'  ✗ {issue}')
        # Auto-fix quotes if that's the only issue
        halfwidth = verify_quotes(content)
        if halfwidth > 0:
            print(f'[constraint] Auto-fixing {halfwidth} half-width quotes...')
            content = fix_chinese_quotes(content)
            with open(md_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print('[constraint] Auto-fix applied. Re-checking...')
            issues2, is_clean2 = preflight_check(content, context=md_path)
            if is_clean2:
                print('[constraint] All issues resolved after auto-fix.')
            else:
                print(f'[constraint] Remaining {len(issues2)} issue(s) require manual attention.')
    else:
        print('[constraint] Preflight PASS')
    
    lines = content.split('\n')

    doc = Document()

    # ── Page setup ──
    section = doc.sections[0]
    section.page_width  = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin    = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin   = Cm(3.18)
    section.right_margin  = Cm(3.18)

    # ── Default style ──
    style = doc.styles['Normal']
    style.font.name = EN_FONT
    style.font.size = Pt(12)
    style.element.rPr.rFonts.set(qn('w:eastAsia'), BODY_FONT)

    add_page_number(doc)

    # ── Parse lines ──
    i = 0
    in_table = False
    table_rows = []
    in_endnotes = False

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Detect endnotes section
        if '## 尾注' in stripped or '## Notes' in stripped or '## 注释' in stripped:
            in_endnotes = True
            p = doc.add_heading('尾注', level=1)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            set_paragraph_spacing(p, 1.5, Pt(18), Pt(6))
            for run in p.runs:
                set_font(run, cn_font=HEAD_FONT, size=Pt(16), bold=True)
            i += 1
            continue

        # Empty lines
        if not stripped:
            i += 1
            continue

        # Horizontal rule
        if stripped == '---':
            # Add a thin paragraph rule
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            set_paragraph_spacing(p, 1.0, Pt(12), Pt(12))
            run = p.add_run('─' * 60)
            set_font(run, cn_font=BODY_FONT, size=Pt(8), bold=False)
            i += 1
            continue

        # ── Tables ──
        if '|' in stripped and not in_table:
            # Check if next line is separator
            if i + 1 < len(lines) and re.match(r'^\|[\s\-|]+\|$', lines[i + 1].strip()):
                in_table = True
                table_rows = []
                i += 1  # Skip current header
                continue

        if in_table:
            # Skip separator row
            if re.match(r'^\|[\s\-|]+\|$', stripped):
                i += 1
                continue
            if '|' in stripped:
                cells = [c.strip() for c in stripped.split('|')[1:-1]]
                table_rows.append(cells)
                i += 1
                # Check if next line ends table
                if i >= len(lines) or '|' not in lines[i]:
                    in_table = False
                    # Write table
                    doc_table = doc.add_table(rows=len(table_rows), cols=len(table_rows[0]) if table_rows else 0)
                    doc_table.alignment = WD_TABLE_ALIGNMENT.CENTER
                    # Style
                    doc_table.style = 'Table Grid'
                    # Populate
                    for row_idx, row_data in enumerate(table_rows):
                        for col_idx, cell_text in enumerate(row_data):
                            cell = doc_table.cell(row_idx, col_idx)
                            cell.text = ''
                            p = cell.paragraphs[0]
                            run = p.add_run(cell_text)
                            if row_idx == 0:
                                set_font(run, cn_font=HEAD_FONT, size=Pt(9), bold=True)
                            else:
                                set_font(run, cn_font=BODY_FONT, size=Pt(9))
                            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                            # Header row shading
                            if row_idx == 0:
                                shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="D9E2F3"/>')
                                cell._element.get_or_add_tcPr().append(shading)
                    doc.add_paragraph()  # spacing after table
                    table_rows = []
                continue
            else:
                in_table = False
                table_rows = []
                continue

        # ── Title (# ) ──
        if stripped.startswith('# ') and not stripped.startswith('## '):
            text = stripped[2:]
            p = doc.add_heading(text, level=0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            set_paragraph_spacing(p, 1.5, Pt(24), Pt(12))
            for run in p.runs:
                set_font(run, cn_font=HEAD_FONT, size=Pt(18), bold=True)
            i += 1
            continue

        # ── Heading 1 (## ) ──
        if stripped.startswith('## '):
            text = stripped[3:]
            if not in_endnotes:
                p = doc.add_heading(text, level=1)
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                set_paragraph_spacing(p, 1.5, Pt(18), Pt(6))
                for run in p.runs:
                    set_font(run, cn_font=HEAD_FONT, size=Pt(16), bold=True)
            i += 1
            continue

        # ── Heading 2 (### ) ──
        if stripped.startswith('### '):
            text = stripped[4:]
            p = doc.add_heading(text, level=2)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            set_paragraph_spacing(p, 1.5, Pt(12), Pt(6))
            for run in p.runs:
                set_font(run, cn_font=HEAD_FONT, size=Pt(14), bold=True)
            i += 1
            continue

        # ── Heading 3 (#### ) ──
        if stripped.startswith('#### '):
            text = stripped[5:]
            p = doc.add_heading(text, level=3)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            set_paragraph_spacing(p, 1.5, Pt(12), Pt(6))
            for run in p.runs:
                set_font(run, cn_font=HEAD_FONT, size=Pt(12), bold=True)
            i += 1
            continue

        # ── Endnote entry ──
        if in_endnotes and re.match(r'^[¹²³⁴⁵⁶⁷⁸⁹⁰]+', stripped):
            # Extract leading superscript number and convert to regular Arabic
            m = re.match(r'^([¹²³⁴⁵⁶⁷⁸⁹⁰]+)(.*)', stripped)
            if m:
                sup_part = m.group(1)
                rest = m.group(2).strip()
                num_str = ''.join(SUP_MAP[c] for c in sup_part)
                # Format as "1. text" with regular (non-superscript) number + period
                formatted = f'{num_str}. {rest}'
            else:
                formatted = stripped
            add_formatted_paragraph(doc, formatted, font_name=BODY_FONT, font_size=Pt(9),
                                     bold=False, alignment=WD_ALIGN_PARAGRAPH.JUSTIFY,
                                     first_indent=False, line_spacing=1.25, space_before=Pt(1), space_after=Pt(1))
            i += 1
            continue

        # ── Regular paragraph ──
        add_formatted_paragraph(doc, stripped, font_name=BODY_FONT, font_size=Pt(12),
                                 bold=False, alignment=WD_ALIGN_PARAGRAPH.JUSTIFY,
                                 first_indent=not in_endnotes, line_spacing=1.5,
                                 space_before=Pt(0), space_after=Pt(3))

        i += 1

    doc.save(docx_path)
    return True


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print('Usage: python md2docx.py <input.md> <output.docx>')
        sys.exit(1)
    md_path  = sys.argv[1]
    docx_path = sys.argv[2]
    if not os.path.exists(md_path):
        print(f'Error: {md_path} not found')
        sys.exit(1)
    md2docx(md_path, docx_path)
    print(f'Done: {docx_path}')
