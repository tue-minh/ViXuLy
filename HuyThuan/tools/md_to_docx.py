#!/usr/bin/env python3
"""Chuyển report/BAO_CAO_TONG_HOP.md thành file Word (.docx) chuẩn báo cáo đồ án.

Chạy:  python tools/md_to_docx.py [--input report/BAO_CAO_TONG_HOP.md]
                                  [--output report/BAO_CAO_TONG_HOP.docx]

Phần Markdown được hỗ trợ: tiêu đề #..####, đoạn văn, **đậm**, *nghiêng*, `mã`,
<sub>/<sup>, danh sách (-, *, 1.), bảng dạng pipe, ảnh ![alt](đường/dẫn), khối mã ```,
khối công thức $$ (số thứ tự \tag{n.m} đặt căn phải), trích dẫn >, khung chèn ảnh
"[Chèn ảnh ...]" / "[Hình ...]" và các thẻ "[cần số liệu|nguồn|xác minh: ...]" (tô vàng). Chú thích "Bảng n.m." / "Hình n.m." được nhận dạng
tự động. Đường dẫn ảnh được tính từ thư mục chứa file Markdown.
"""
import argparse
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_COLOR_INDEX, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Mm, Pt, RGBColor
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent

FONT = "Times New Roman"
CODE_FONT = "Consolas"
BODY_PT = 13
LINE = 1.35
NAVY = RGBColor(0x1F, 0x4E, 0x79)
TEXT_WIDTH_CM = 16.0          # 21,0 - 3,0 - 2,0
FIG_WIDTH_CM = 15.5
FIG_MAX_HEIGHT_CM = 22.0

COVER = {
    "school": "[TÊN TRƯỜNG ĐẠI HỌC / HỌC VIỆN]",
    "faculty": "[TÊN KHOA / BỘ MÔN]",
    "kind": "BÁO CÁO ĐỒ ÁN MÔN HỌC",
    "course": "[TÊN MÔN HỌC]",
    "topic": ("THIẾT KẾ HỆ THỐNG ĐIỀU KHIỂN VÀ GIÁM SÁT TỐC ĐỘ ĐỘNG CƠ DC SỬ DỤNG "
              "VI ĐIỀU KHIỂN ATMEGA8L-8P VÀ IC CẦU H DRV8872DDA"),
    "people": [
        ("Giảng viên hướng dẫn: ", "[Học hàm, Học vị, Họ và tên]"),
        ("Sinh viên thực hiện: ", "[Họ và tên] — MSSV: [MSSV]"),
        ("Lớp: ", "[Tên lớp]"),
    ],
    "date": "[Địa điểm], tháng [XX] năm [YYYY]",
}
TOC_HINT = "Mục lục tự động (cập nhật khi mở bằng Microsoft Word)."

INLINE = re.compile(r"""
    (?P<bi>\*\*\*(?P<bi_t>.+?)\*\*\*)
  | (?P<b>\*\*(?P<b_t>.+?)\*\*)
  | (?P<i>(?<![\w*])\*(?P<i_t>[^\s*][^*]*?)\*(?![\w*]))
  | (?P<note>`?\[cần\ (?:số\ liệu|nguồn|xác\ minh)[^\]]*\]`?)
  | (?P<code>`(?P<code_t>[^`]+)`)
  | (?P<math>(?<![\\$\w])\$(?P<math_t>[^\s$](?:[^$\n]*?[^\s$])?)\$(?![\w$]))
  | (?P<img>!\[[^\]]*\]\([^)]*\))
  | (?P<link>\[(?P<link_t>[^\]]+)\]\((?P<link_u>[^)]+)\))
  | (?P<sub><sub>(?P<sub_t>.*?)</sub>)
  | (?P<sup><sup>(?P<sup_t>.*?)</sup>)
  | (?P<br><br\s*/?>)
""", re.X | re.I)

RE_HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
RE_HR = re.compile(r"^\s*([-*_])(\s*\1){2,}\s*$")
RE_IMAGE = re.compile(r"^\s*!\[(.*?)\]\((.*?)\)\s*$")
RE_LIST = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")
RE_TABLE_SEP = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")
RE_CAPTION = re.compile(r"^(Bảng|Hình)\s+\d+(?:\.\d+)*\s*[.:]")
RE_CAPTION_SPLIT = re.compile(r"^((?:Bảng|Hình)\s+\d+(?:\.\d+)*\s*[.:])\s*(.*)$", re.S)
RE_FRAME = re.compile(r"^\[(?:Chèn|Khung|Vị trí|Hình)[^\]]*\]$", re.I)
RE_REF = re.compile(r"^\[\d+\]\s")

LATEX_SYMBOLS = {
    "mu": "µ", "Omega": "Ω", "omega": "ω", "pm": "±", "times": "×", "approx": "≈",
    "ge": "≥", "geq": "≥", "le": "≤", "leq": "≤", "neq": "≠", "Delta": "Δ", "delta": "δ",
    "alpha": "α", "beta": "β", "gamma": "γ", "theta": "θ", "tau": "τ", "lambda": "λ",
    "phi": "φ", "sigma": "σ", "pi": "π", "cdot": "·", "rightarrow": "→", "to": "→",
    "leftarrow": "←", "leftrightarrow": "↔", "infty": "∞", "circ": "°", "degree": "°",
    "sum": "Σ", "sqrt": "√", "left": "", "right": "", "quad": " ", "qquad": "  ",
    "lfloor": "⌊", "rfloor": "⌋", "lceil": "⌈", "rceil": "⌉", "varepsilon": "ε",
    "epsilon": "ε", "in": "∈", "Longleftrightarrow": "⟺", "Leftrightarrow": "⇔",
    "Rightarrow": "⇒", "Longrightarrow": "⟹", "ne": "≠", "sim": "~", "div": "÷",
    "propto": "∝", "ldots": "…", "cdots": "⋯", "rho": "ρ", "eta": "η", "Sigma": "Σ",
}
BRACE_L, BRACE_R, UNDERSCORE = "\ue001", "\ue002", "\ue003"   # giữ chỗ cho \{ \} \_
TEXT_CMDS = "text|textbf|textit|mathrm|mathbf|mathit|operatorname"
ARG = r"\{((?:[^{}]|\{[^{}]*\})*)\}"
RE_LATEX_TAG = re.compile(r"\\tag\*?\s*\{([^{}]*)\}")
RE_LATEX_TEXT = re.compile(r"\\(?:" + TEXT_CMDS + r")\s*" + ARG)
RE_LATEX_FRAC = re.compile(r"\\frac\s*" + ARG + r"\s*" + ARG)
RE_LATEX_SQRT = re.compile(r"\\sqrt\s*" + ARG)
RE_LATEX_BRACES = re.compile(r"(?<![_^])\{([^{}]*)\}")
RE_MATH_SCRIPT = re.compile(r"([_^])(\{[^{}]*\}|[^\s{}])")


def latex_to_unicode(s):
    """Đổi biểu thức LaTeX đơn giản sang ký tự Unicode (giữ _{..} và ^{..} cho add_math)."""
    s = RE_LATEX_TAG.sub("", s)                        # số thứ tự do math_block xử lý
    s = s.replace("\\{", BRACE_L).replace("\\}", BRACE_R).replace("\\_", UNDERSCORE)
    s = re.sub(r"\^\s*\{?\\(?:circ|degree)\}?", "°", s)
    s = re.sub(r"\\(?:left|right)\s*\.", "", s)
    s = re.sub(r"\\[,;:! ]", " ", s)
    s = re.sub(r"\\([%&#$])", r"\1", s)
    # đổi ký hiệu trước khi bóc \text{..}: \mu\text{s} không bị dính thành "mus"
    s = re.sub(r"\\([A-Za-z]+)",
               lambda m: m[0] if re.fullmatch(TEXT_CMDS + "|frac|sqrt", m[1])
               else LATEX_SYMBOLS.get(m[1], m[1]), s)
    s = RE_LATEX_SQRT.sub(lambda m: "√(" + m[1] + ")", s)
    prev = None
    while prev != s:                                   # lồng nhau: \frac{\text{a}}{b}
        prev = s
        s = RE_LATEX_TEXT.sub(r"\1", s)
        s = RE_LATEX_FRAC.sub(lambda m: f"{paren(m[1])}/{paren(m[2])}", s)
    prev = None
    while prev != s:
        prev = s
        s = RE_LATEX_BRACES.sub(r"\1", s)
    s = re.sub(r"Δ\s*(?=[A-Za-z](?![A-Za-z]))", "Δ", s)    # \Delta D -> ΔD
    s = re.sub(r"Δ(?=[A-Za-z]{2,})", "Δ ", s)                # \Delta\text{RPM} -> Δ RPM
    s = re.sub(r"µ\s+(?=[sFHAVW](?![A-Za-z]))", "µ", s)      # \mu s, \mu F -> µs, µF
    s = re.sub(r"([⌊⌈])\s+|\s+([⌋⌉])", lambda m: m[1] or m[2], s)
    return re.sub(r"[ \t]{2,}", " ", s).strip()


def paren(x):
    """Bỏ ngoặc thừa quanh tử số/mẫu số đơn giản khi đổi \\frac sang a/b."""
    x = x.strip()
    return x if re.fullmatch(r"[\w.,°µΩ%]+(?:[_^](?:\{[^{}]*\}|\w))?", x) else f"({x})"


def restore_literals(text):
    return text.replace(BRACE_L, "{").replace(BRACE_R, "}").replace(UNDERSCORE, "_")


# ------------------------------------------------------------ XML helpers
def fix_rfonts(rpr, name=FONT):
    """Đặt cả bốn thuộc tính font và bỏ thuộc tính theme (theme sẽ ghi đè font)."""
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.insert(0, rf)
    for attr in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        rf.attrib.pop(qn("w:" + attr), None)
    for attr in ("ascii", "hAnsi", "eastAsia", "cs"):
        rf.set(qn("w:" + attr), name)


PPR_AFTER_PBDR = ("w:shd", "w:tabs", "w:suppressAutoHyphens", "w:kinsoku", "w:wordWrap",
                  "w:overflowPunct", "w:topLinePunct", "w:autoSpaceDE", "w:autoSpaceDN",
                  "w:bidi", "w:adjustRightInd", "w:snapToGrid", "w:spacing", "w:ind",
                  "w:contextualSpacing", "w:mirrorIndents", "w:suppressOverlap", "w:jc",
                  "w:textDirection", "w:textAlignment", "w:textboxTightWrap", "w:outlineLvl",
                  "w:divId", "w:cnfStyle", "w:rPr", "w:sectPr", "w:pPrChange")


def shade_paragraph(par, fill):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    par._p.get_or_add_pPr().insert_element_before(shd, *PPR_AFTER_PBDR[1:])


def border_paragraph(par, sides, val="single", sz=6, color="1F4E79", space=6):
    """sides: danh sách cạnh (cùng kiểu) hoặc dict {cạnh: (sz, màu)} theo thứ tự top,left,bottom,right."""
    bdr = OxmlElement("w:pBdr")
    spec = sides if isinstance(sides, dict) else {s: (sz, color) for s in sides}
    for side, (side_sz, side_color) in spec.items():
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:val"), val)
        el.set(qn("w:sz"), str(side_sz))
        el.set(qn("w:space"), str(space))
        el.set(qn("w:color"), side_color)
        bdr.append(el)
    par._p.get_or_add_pPr().insert_element_before(bdr, *PPR_AFTER_PBDR)


def shade_cell(cell, fill):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    cell._tc.get_or_add_tcPr().insert_element_before(
        shd, "w:noWrap", "w:tcMar", "w:textDirection", "w:tcFitText", "w:vAlign", "w:hideMark")


def add_field(par, instr, placeholder="", dirty=False):
    """Chèn trường Word phức hợp (PAGE, TOC...)."""
    def fld_run(kind):
        run = par.add_run()
        el = OxmlElement("w:fldChar")
        el.set(qn("w:fldCharType"), kind)
        if dirty and kind == "begin":
            el.set(qn("w:dirty"), "true")
        run._r.append(el)
        return run

    fld_run("begin")
    run = par.add_run()
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = f" {instr} "
    run._r.append(it)
    fld_run("separate")
    holder = par.add_run(placeholder)
    fld_run("end")
    return holder


# ------------------------------------------------------------ styles
def style_font(style, size=None, bold=None, italic=None, color=None, name=FONT):
    style.font.name = name
    fix_rfonts(style.element.get_or_add_rPr(), name)
    if size is not None:
        style.font.size = Pt(size)
    if bold is not None:
        style.font.bold = bold
    if italic is not None:
        style.font.italic = italic
    if color is not None:
        style.font.color.rgb = color


def style_para(style, align=None, before=0, after=4, line=LINE, keep_next=None,
               page_break=None, left=None, first=None):
    pf = style.paragraph_format
    pf.alignment = align
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    if keep_next is not None:
        pf.keep_with_next = keep_next
    if page_break is not None:
        pf.page_break_before = page_break
    if left is not None:
        pf.left_indent = Cm(left)
    if first is not None:
        pf.first_line_indent = Cm(first)


def setup_document(doc):
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    sec.left_margin, sec.right_margin = Cm(3.0), Cm(2.0)
    sec.top_margin, sec.bottom_margin = Cm(2.0), Cm(2.0)
    sec.header_distance = sec.footer_distance = Cm(1.0)

    # docDefaults: bỏ font theme để Times New Roman áp dụng cho mọi kiểu
    defaults = doc.styles.element.find(qn("w:docDefaults"))
    if defaults is not None:
        rpr = defaults.find(qn("w:rPrDefault")).find(qn("w:rPr"))
        fix_rfonts(rpr)

    st = doc.styles
    style_font(st["Normal"], BODY_PT, color=RGBColor(0x1A, 0x1A, 0x1A))
    style_para(st["Normal"], WD_ALIGN_PARAGRAPH.JUSTIFY, 0, 4, LINE)

    headings = {
        1: dict(size=16, color=NAVY, italic=False, before=0, after=14,
                align=WD_ALIGN_PARAGRAPH.CENTER, page_break=True),
        2: dict(size=14, color=NAVY, italic=False, before=14, after=6,
                align=WD_ALIGN_PARAGRAPH.LEFT, page_break=False),
        3: dict(size=13, color=RGBColor(0x1A, 0x1A, 0x1A), italic=True, before=10, after=4,
                align=WD_ALIGN_PARAGRAPH.LEFT, page_break=False),
        4: dict(size=13, color=RGBColor(0x1A, 0x1A, 0x1A), italic=True, before=8, after=3,
                align=WD_ALIGN_PARAGRAPH.LEFT, page_break=False),
    }
    for level, h in headings.items():
        style = st[f"Heading {level}"]
        style_font(style, h["size"], True, h["italic"], h["color"])
        style.font.all_caps = level == 1
        style_para(style, h["align"], h["before"], h["after"], 1.2, True, h["page_break"])

    cap = st["Caption"]
    style_font(cap, 12, False, False, RGBColor(0x1A, 0x1A, 0x1A))
    style_para(cap, WD_ALIGN_PARAGRAPH.CENTER, 4, 10, 1.15)

    # kiểu mục lục (Word dùng khi cập nhật trường TOC)
    for level, (left, bold) in enumerate([(0.0, True), (0.7, False), (1.4, False)], start=1):
        style = st.add_style(f"toc {level}", WD_STYLE_TYPE.PARAGRAPH)
        style.base_style = st["Normal"]
        style_font(style, BODY_PT, bold)
        style_para(style, WD_ALIGN_PARAGRAPH.LEFT, 2 if level > 1 else 6, 2, 1.15, left=left)


def enable_update_fields(doc):
    """Thêm <w:updateFields w:val="true"/> đúng thứ tự schema của settings.xml."""
    settings = doc.settings.element
    el = OxmlElement("w:updateFields")
    el.set(qn("w:val"), "true")
    later = {"hdrShapeDefaults", "footnotePr", "endnotePr", "compat", "docVars", "rsids",
             "mathPr", "attachedSchema", "themeFontLang", "clrSchemeMapping",
             "doNotIncludeSubdocsInStats", "doNotAutoCompressPictures", "forceUpgrade",
             "captions", "readModeInkLockDown", "smartTagType", "schemaLibrary",
             "shapeDefaults", "doNotEmbedSmartTags", "decimalSymbol", "listSeparator"}
    for child in settings:
        if child.tag.split("}")[1] in later:
            child.addprevious(el)
            return
    settings.append(el)


# ------------------------------------------------------------ runs & paragraphs
def add_run(par, text, bold=False, italic=False, size=None, font=None, sub=False, sup=False,
            highlight=False, color=None):
    run = par.add_run(text)
    run.bold = bold or None
    run.italic = italic or None
    if size:
        run.font.size = Pt(size)
    if font:
        run.font.name = font
        fix_rfonts(run._r.get_or_add_rPr(), font)
    if sub:
        run.font.subscript = True
    if sup:
        run.font.superscript = True
    if highlight:
        run.font.highlight_color = WD_COLOR_INDEX.YELLOW
    if color is not None:
        run.font.color.rgb = color
    return run


def add_math(par, expr, **fmt):
    """Thêm biểu thức LaTeX đã đổi sang Unicode; _x và ^x thành chỉ số dưới/trên."""
    text = latex_to_unicode(expr)
    pos = 0
    for m in RE_MATH_SCRIPT.finditer(text):
        if m.start() > pos:
            add_run(par, restore_literals(text[pos:m.start()]), **fmt)
        key = "sub" if m[1] == "_" else "sup"
        add_run(par, restore_literals(m[2].strip("{}")), **{**fmt, key: True})
        pos = m.end()
    if pos < len(text):
        add_run(par, restore_literals(text[pos:]), **fmt)


def add_inline(par, text, **fmt):
    """Phân tích Markdown nội dòng và thêm các run vào đoạn văn."""
    pos = 0
    for m in INLINE.finditer(text):
        if m.start() > pos:
            add_run(par, text[pos:m.start()], **fmt)
        pos = m.end()
        kind = m.lastgroup
        if kind == "bi":
            add_inline(par, m["bi_t"], **{**fmt, "bold": True, "italic": True})
        elif kind == "b":
            add_inline(par, m["b_t"], **{**fmt, "bold": True})
        elif kind == "i":
            add_inline(par, m["i_t"], **{**fmt, "italic": True})
        elif kind == "code":
            size = 10.5 if (fmt.get("size") or BODY_PT) >= 12 else 9   # 9 pt trong bảng
            add_run(par, m["code_t"], **{**fmt, "font": CODE_FONT, "size": size})
        elif kind == "math":
            add_math(par, m["math_t"], **fmt)
        elif kind == "note":
            add_run(par, m[0].strip("`"), **{**fmt, "highlight": True})
        elif kind == "img":
            add_run(par, m[0], **fmt)
        elif kind == "link":
            add_inline(par, m["link_t"], **fmt)
        elif kind == "sub":
            add_run(par, m["sub_t"], **{**fmt, "sub": True})
        elif kind == "sup":
            add_run(par, m["sup_t"], **{**fmt, "sup": True})
        elif kind == "br":
            par.add_run().add_break()
    if pos < len(text):
        add_run(par, text[pos:], **fmt)


def new_par(container, style=None, align=None, before=None, after=None, line=None,
            keep_next=False, left=None, first=None):
    par = container.add_paragraph(style=style)
    pf = par.paragraph_format
    if align is not None:
        pf.alignment = align
    if before is not None:
        pf.space_before = Pt(before)
    if after is not None:
        pf.space_after = Pt(after)
    if line is not None:
        pf.line_spacing = line
    if keep_next:
        pf.keep_with_next = True
    if left is not None:
        pf.left_indent = Cm(left)
    if first is not None:
        pf.first_line_indent = Cm(first)
    return par


# ------------------------------------------------------------ cover & TOC
def build_cover(doc):
    center = WD_ALIGN_PARAGRAPH.CENTER

    def line(text, size, bold=False, color=None, before=0, after=0, align=center, left=None):
        par = new_par(doc, align=align, before=before, after=after, line=1.2, left=left)
        add_run(par, text, bold=bold, size=size, color=color)
        return par

    line(COVER["school"], 14, True, before=12)
    line(COVER["faculty"], 14, True, before=4)
    rule = line("", 6, after=0)
    border_paragraph(rule, ["bottom"], sz=8, space=1)
    line(COVER["kind"], 20, True, NAVY, before=70)
    line(COVER["course"], 16, True, before=10)
    line("Đề tài:", 14, False, before=44, after=6)
    line(COVER["topic"], 18, True, NAVY, after=0)
    for i, (label, value) in enumerate(COVER["people"]):
        par = new_par(doc, align=WD_ALIGN_PARAGRAPH.LEFT, before=70 if i == 0 else 8,
                      after=0, line=1.2, left=4.2, first=0)
        add_run(par, label, size=13)
        add_run(par, value, bold=True, size=13)
    line(COVER["date"], 13, True, before=90)

    # đoạn ngắt section: cover là section riêng để chỉ trang bìa có khung viền
    doc.add_section(WD_SECTION.NEW_PAGE)
    cover, body = doc.sections[0], doc.sections[-1]
    cover.different_first_page_header_footer = True       # bìa không có số trang
    body.different_first_page_header_footer = False
    add_page_border(cover)
    add_page_number_footer(body)


def add_page_border(section):
    """Khung viền kép quanh trang bìa (chỉ áp dụng cho section 1)."""
    borders = OxmlElement("w:pgBorders")
    borders.set(qn("w:offsetFrom"), "page")
    for side in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:val"), "double")
        el.set(qn("w:sz"), "6")
        el.set(qn("w:space"), "24")
        el.set(qn("w:color"), "1F4E79")
        borders.append(el)
    section._sectPr.find(qn("w:pgMar")).addnext(borders)


def add_page_number_footer(section):
    footer = section.footer
    footer.is_linked_to_previous = False
    par = footer.paragraphs[0]
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    holder = add_field(par, "PAGE", "1")
    holder.font.size = Pt(12)


def build_toc(doc):
    title = new_par(doc, align=WD_ALIGN_PARAGRAPH.CENTER, before=0, after=14, line=1.2,
                    keep_next=True)
    add_run(title, "MỤC LỤC", bold=True, size=16, color=NAVY)
    par = new_par(doc, align=WD_ALIGN_PARAGRAPH.LEFT, line=1.15)
    holder = add_field(par, r'TOC \o "1-3" \h \z \u', TOC_HINT, dirty=True)
    holder.italic = True


# ------------------------------------------------------------ markdown blocks
class Converter:
    def __init__(self, doc, base_dir):
        self.doc = doc
        self.base = base_dir
        self.stats = {"headings": 0, "paragraphs": 0, "tables": 0, "images": 0,
                      "missing_images": 0, "chapters": 0}

    # ---- block dispatch
    def convert(self, lines):
        i, n = 0, len(lines)
        skipping_toc = False
        while i < n:
            line = lines[i]
            if not line.strip():
                i += 1
                continue
            m = RE_HEADING.match(line)
            if m:
                level, text = len(m.group(1)), re.sub(r"\s*\{#[^}]*\}\s*$", "", m.group(2))
                if level == 1:
                    skipping_toc = text.strip(" *").lower() in ("mục lục", "table of contents")
                if not skipping_toc:
                    self.heading(level, text)
                i += 1
                continue
            if skipping_toc:
                i += 1
                continue
            if line.strip().startswith("```"):
                i = self.code_block(lines, i)
            elif line.strip().startswith("$$"):
                i = self.math_block(lines, i)
            elif RE_HR.match(line):
                i += 1
            elif RE_IMAGE.match(line):
                i = self.image(lines, i)
            elif "|" in line and i + 1 < n and RE_TABLE_SEP.match(lines[i + 1]):
                i = self.table(lines, i)
            elif line.lstrip().startswith(">"):
                i = self.quote(lines, i)
            elif RE_LIST.match(line):
                i = self.list_block(lines, i)
            else:
                i = self.paragraph(lines, i)

    @staticmethod
    def starts_block(lines, i):
        line = lines[i]
        return bool(
            RE_HEADING.match(line) or RE_LIST.match(line) or RE_IMAGE.match(line)
            or RE_HR.match(line) or line.strip().startswith(("```", "$$", ">"))
            or ("|" in line and i + 1 < len(lines) and RE_TABLE_SEP.match(lines[i + 1])))

    # ---- headings
    def heading(self, level, text):
        level = min(level, 4)
        par = self.doc.add_paragraph(style=f"Heading {level}")
        add_inline(par, text.strip())
        self.stats["headings"] += 1
        if level == 1:
            self.stats["chapters"] += 1

    # ---- paragraphs, captions, references, placeholder frames
    def paragraph(self, lines, i):
        parts = []
        while i < len(lines) and lines[i].strip() and (not parts or not self.starts_block(lines, i)):
            raw = lines[i].rstrip("\n")
            parts.append(raw.strip() + ("<br>" if raw.endswith("  ") or raw.endswith("\\") else ""))
            i += 1
        text = " ".join(parts).replace("\\<br>", "<br>")
        self.stats["paragraphs"] += 1
        plain = text.strip("*_ ")

        if RE_CAPTION.match(plain):
            self.caption(plain)
        elif RE_FRAME.match(plain):
            self.frame(plain)
        elif RE_REF.match(text):
            par = new_par(self.doc, align=WD_ALIGN_PARAGRAPH.LEFT, left=1.0, first=-1.0, after=3,
                          line=1.2)
            add_inline(par, text)
        else:
            add_inline(new_par(self.doc), text)
        return i

    def caption(self, text):
        text = text.replace("**", "")
        m = RE_CAPTION_SPLIT.match(text)
        label, rest = m.groups() if m else ("", text)
        par = new_par(self.doc, style="Caption", keep_next=label.startswith("Bảng"))
        if label:
            add_run(par, label + " ", bold=True)
        add_inline(par, rest)

    def frame(self, text):
        par = new_par(self.doc, align=WD_ALIGN_PARAGRAPH.CENTER, before=8, after=8, line=1.15,
                      left=1.0)
        par.paragraph_format.right_indent = Cm(1.0)
        border_paragraph(par, ["top", "left", "bottom", "right"], "dashed", 8, "7F8FA6", 8)
        shade_paragraph(par, "F2F4F8")
        for _ in range(3):
            par.add_run().add_break()
        label = re.sub(r"[*`]", "", text[1:-1]).strip()    # không để lộ ký hiệu Markdown
        add_run(par, label, italic=True, size=12, color=RGBColor(0x40, 0x4A, 0x5A))
        for _ in range(3):
            par.add_run().add_break()

    # ---- images
    def image(self, lines, i):
        alt, rel = RE_IMAGE.match(lines[i]).groups()
        path = (self.base / rel.strip().split(" ")[0]).resolve()
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        has_caption = j < len(lines) and RE_CAPTION.match(lines[j].strip("*_ \n"))
        par = new_par(self.doc, align=WD_ALIGN_PARAGRAPH.CENTER, before=6, after=2, line=1.0,
                      keep_next=True)
        if path.is_file():
            with Image.open(path) as img:
                w_px, h_px = img.size
            width = Cm(FIG_WIDTH_CM)
            if FIG_WIDTH_CM * h_px / w_px > FIG_MAX_HEIGHT_CM:
                width = Cm(FIG_MAX_HEIGHT_CM * w_px / h_px)
            par.add_run().add_picture(str(path), width=width)
            self.stats["images"] += 1
        else:
            add_run(par, f"[Thiếu ảnh: {rel}]", bold=True, color=RGBColor(0xC0, 0, 0))
            self.stats["missing_images"] += 1
            print(f"CẢNH BÁO: không tìm thấy ảnh {path}", file=sys.stderr)
        if not has_caption and alt.strip():
            self.caption(alt.strip())
        return i + 1

    # ---- code & math
    def code_block(self, lines, i):
        i += 1
        body = []
        while i < len(lines) and not lines[i].strip().startswith("```"):
            body.append(lines[i].rstrip("\n"))
            i += 1
        par = new_par(self.doc, align=WD_ALIGN_PARAGRAPH.LEFT, before=4, after=8, line=1.0,
                      left=0.3)
        par.paragraph_format.right_indent = Cm(0.1)
        shade_paragraph(par, "F4F6F9")
        thin = (4, "CBD5E1")
        border_paragraph(par, {"top": thin, "left": (18, "2E75B6"), "bottom": thin,
                               "right": thin}, space=4)
        for k, code_line in enumerate(body):
            run = add_run(par, code_line.replace("\t", "    "), font=CODE_FONT, size=9.5)
            if k < len(body) - 1:
                run.add_break()
        return i + 1

    def math_block(self, lines, i):
        """Công thức $$...$$ một dòng hoặc nhiều dòng; bỏ hẳn dấu $$."""
        text, body = lines[i].strip()[2:], []
        while True:
            if "$$" in text:
                body.append(text.split("$$")[0])
                i += 1
                break
            body.append(text)
            i += 1
            if i >= len(lines):
                break
            text = lines[i].strip()
        expr = " ".join(t.strip() for t in body if t.strip())
        tag = RE_LATEX_TAG.search(expr)
        expr = RE_LATEX_TAG.sub("", expr).strip()
        if not tag:
            par = new_par(self.doc, align=WD_ALIGN_PARAGRAPH.CENTER, before=4, after=8)
            add_math(par, expr)
            return i
        number = f"({tag[1].strip()})"
        if len(latex_to_unicode(expr)) > 70:           # công thức dài: số thứ tự xuống dòng riêng
            par = new_par(self.doc, align=WD_ALIGN_PARAGRAPH.CENTER, before=4, after=0,
                          keep_next=True)
            add_math(par, expr)
            num = new_par(self.doc, align=WD_ALIGN_PARAGRAPH.RIGHT, before=0, after=8)
            add_run(num, number)
            return i
        par = new_par(self.doc, align=WD_ALIGN_PARAGRAPH.LEFT, before=4, after=8)
        tabs = par.paragraph_format.tab_stops
        tabs.add_tab_stop(Cm(TEXT_WIDTH_CM / 2), WD_TAB_ALIGNMENT.CENTER)
        tabs.add_tab_stop(Cm(TEXT_WIDTH_CM), WD_TAB_ALIGNMENT.RIGHT)
        add_run(par, "\t")
        add_math(par, expr)
        add_run(par, "\t" + number)
        return i

    # ---- quote
    def quote(self, lines, i):
        body = []
        while i < len(lines) and lines[i].lstrip().startswith(">"):
            body.append(lines[i].lstrip()[1:].strip())
            i += 1
        text = " ".join(t for t in body if t)
        if RE_FRAME.match(text):
            self.frame(text)
            return i
        par = new_par(self.doc, align=WD_ALIGN_PARAGRAPH.LEFT, before=4, after=8, line=1.2,
                      left=0.8)
        shade_paragraph(par, "F2F4F8")
        border_paragraph(par, ["left"], sz=18, color="BF8F00", space=8)
        add_inline(par, text, size=12)
        return i

    # ---- lists (đánh dấu thủ công để không phải xử lý numbering.xml)
    def list_block(self, lines, i):
        items = []                      # [indent, marker, text]
        while i < len(lines):
            line = lines[i]
            m = RE_LIST.match(line)
            if m:
                items.append([len(m.group(1).expandtabs(4)), m.group(2), m.group(3).strip()])
            elif line.strip() and line.startswith((" ", "\t")) and items:
                items[-1][2] += " " + line.strip()
            elif not line.strip() and i + 1 < len(lines) and RE_LIST.match(lines[i + 1]):
                pass
            else:
                break
            i += 1
        indents = sorted({it[0] for it in items})
        for indent, marker, text in items:
            level = indents.index(indent)
            bullet = marker if marker[0].isdigit() else ("•" if level == 0 else "–")
            left = 0.9 + 0.8 * level
            par = new_par(self.doc, align=WD_ALIGN_PARAGRAPH.JUSTIFY, after=2, line=1.25,
                          left=left, first=-0.7)
            par.paragraph_format.tab_stops.add_tab_stop(Cm(left))
            add_run(par, bullet + "\t")
            add_inline(par, text)
        self.stats["paragraphs"] += len(items)
        return i

    # ---- tables
    @staticmethod
    def split_row(line):
        line = line.strip()
        if line.startswith("|"):
            line = line[1:]
        if line.endswith("|") and not line.endswith("\\|"):
            line = line[:-1]
        return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line)]

    def table(self, lines, i):
        header = self.split_row(lines[i])
        aligns = []
        for cell in self.split_row(lines[i + 1]):
            if cell.startswith(":") and cell.endswith(":"):
                aligns.append(WD_ALIGN_PARAGRAPH.CENTER)
            elif cell.endswith(":"):
                aligns.append(WD_ALIGN_PARAGRAPH.RIGHT)
            else:
                aligns.append(WD_ALIGN_PARAGRAPH.LEFT)
        i += 2
        rows = []
        while i < len(lines) and lines[i].strip() and "|" in lines[i]:
            rows.append(self.split_row(lines[i]))
            i += 1
        cols = len(header)
        rows = [(r + [""] * cols)[:cols] for r in rows]
        aligns = (aligns + [WD_ALIGN_PARAGRAPH.LEFT] * cols)[:cols]

        table = self.doc.add_table(rows=1 + len(rows), cols=cols)
        table.style = "Table Grid"
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        self.style_table(table)

        weights = []
        for c in range(cols):
            longest = max([len(re.sub(r"[*`]", "", header[c]))] +
                          [len(re.sub(r"[*`]", "", r[c])) for r in rows])
            weights.append(min(max(longest, 6), 45))
        # độ rộng cột theo twips, tổng đúng bằng 16,0 cm (cột cuối bù phần làm tròn)
        total = Cm(TEXT_WIDTH_CM).twips
        widths = [int(total * w / sum(weights)) for w in weights]
        widths[-1] += total - sum(widths)
        self.fix_table_width(table, widths)

        for r, cells in enumerate([header] + rows):
            row = table.rows[r]
            trpr = row._tr.get_or_add_trPr()
            trpr.append(OxmlElement("w:cantSplit"))
            if r == 0:
                trpr.append(OxmlElement("w:tblHeader"))
            for c, text in enumerate(cells):
                cell = row.cells[c]
                tc_w = cell._tc.get_or_add_tcPr().get_or_add_tcW()
                tc_w.set(qn("w:w"), str(widths[c]))
                tc_w.set(qn("w:type"), "dxa")
                cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
                par = cell.paragraphs[0]
                par.alignment = WD_ALIGN_PARAGRAPH.CENTER if r == 0 else aligns[c]
                par.paragraph_format.space_after = Pt(0)
                par.paragraph_format.line_spacing = 1.15
                add_inline(par, text, size=10.5, bold=(r == 0))
                if r == 0:
                    shade_cell(cell, "D9E2F3")
        spacer = new_par(self.doc, before=0, after=4, line=1.0)
        add_run(spacer, "", size=4)
        self.stats["tables"] += 1
        return i

    @staticmethod
    def fix_table_width(table, widths):
        """tblW = tổng độ rộng (dxa), tblLayout = fixed, tblGrid theo twips."""
        tbl = table._tbl
        tbl_w = tbl.tblPr.find(qn("w:tblW"))
        if tbl_w is None:
            tbl_w = OxmlElement("w:tblW")
            tbl.tblPr.insert_element_before(
                tbl_w, "w:jc", "w:tblCellSpacing", "w:tblInd", "w:tblBorders", "w:shd",
                "w:tblLayout", "w:tblCellMar", "w:tblLook")
        tbl_w.set(qn("w:w"), str(sum(widths)))
        tbl_w.set(qn("w:type"), "dxa")
        layout = tbl.tblPr.find(qn("w:tblLayout"))
        if layout is None:
            layout = OxmlElement("w:tblLayout")
            tbl.tblPr.insert_element_before(layout, "w:tblCellMar", "w:tblLook")
        layout.set(qn("w:type"), "fixed")
        for grid_col, w in zip(tbl.tblGrid.findall(qn("w:gridCol")), widths):
            grid_col.set(qn("w:w"), str(w))

    @staticmethod
    def style_table(table):
        tbl_pr = table._tbl.tblPr
        borders = OxmlElement("w:tblBorders")
        for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
            el = OxmlElement(f"w:{side}")
            el.set(qn("w:val"), "single")
            el.set(qn("w:sz"), "4")
            el.set(qn("w:space"), "0")
            el.set(qn("w:color"), "7F8FA6")
            borders.append(el)
        tbl_pr.insert_element_before(borders, "w:shd", "w:tblLayout", "w:tblCellMar", "w:tblLook")
        margins = OxmlElement("w:tblCellMar")
        for side, w in (("top", 40), ("left", 90), ("bottom", 40), ("right", 90)):
            el = OxmlElement(f"w:{side}")
            el.set(qn("w:w"), str(w))
            el.set(qn("w:type"), "dxa")
            margins.append(el)
        tbl_pr.insert_element_before(margins, "w:tblLook")


# ------------------------------------------------------------ main
def read_markdown(path):
    text = path.read_text(encoding="utf-8-sig")
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    if text.startswith("---\n"):                       # bỏ YAML front matter
        end = text.find("\n---", 4)
        if end != -1:
            text = text[end + 4:]
    return text.splitlines()


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--input", type=Path, default=ROOT / "report" / "BAO_CAO_TONG_HOP.md")
    parser.add_argument("--output", type=Path, default=ROOT / "report" / "BAO_CAO_TONG_HOP.docx")
    args = parser.parse_args()

    src = args.input.resolve()
    if not src.is_file():
        sys.exit(f"Không tìm thấy file Markdown: {src}")

    doc = Document()
    setup_document(doc)
    build_cover(doc)
    build_toc(doc)
    converter = Converter(doc, src.parent)
    converter.convert(read_markdown(src))
    enable_update_fields(doc)

    props = doc.core_properties
    props.title = "Báo cáo đồ án: Điều khiển và giám sát tốc độ động cơ DC"
    props.author = props.last_modified_by = ""
    props.comments = ""

    args.output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(args.output)
    print(f"Đã tạo {args.output} — {converter.stats}")


if __name__ == "__main__":
    main()
