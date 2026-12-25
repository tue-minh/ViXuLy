#!/usr/bin/env python3
"""Verify the generated Word report (report/BAO_CAO_TONG_HOP.docx)."""

import argparse
import re
import sys
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

DEFAULT_PATH = Path(__file__).resolve().parent.parent / "report" / "BAO_CAO_TONG_HOP.docx"
MIN_SIZE_BYTES = 10240
PAGE_WIDTH_CM = 21.0
PAGE_HEIGHT_CM = 29.7
LEFT_MARGIN_CM = 3.0
TOP_MARGIN_CM = 2.0
RIGHT_MARGIN_CM = 2.0
BOTTOM_MARGIN_CM = 2.0
TOLERANCE_CM = 0.2

LEAK_PATTERNS = (
    ("**", re.compile(r"\*\*")),
    ("###", re.compile(r"###")),
    ("## ", re.compile(r"(?<!#)## ")),
    ("```", re.compile(r"```")),
    ("$$", re.compile(r"\$\$")),
)

LATEX_PATTERNS = (
    ("tagN", re.compile(r"\btag\d")),
    ("lfloor", re.compile(r"lfloor")),
    ("rfloor", re.compile(r"rfloor")),
    ("frac", re.compile(r"\\?frac(?:\{|\b)")),
    ("varepsilon", re.compile(r"varepsilon")),
    ("Delta", re.compile(r"Delta[A-Za-z]")),
)
STRAY_BACKSLASH_RE = re.compile(r"\\")
DRIVE_PATH_RE = re.compile(r"[A-Za-z]:\\[^\s\"'<>|]*")

TRACE_TOKENS = (
    "placeholder",
    "sinh tự động",
    "tuyệt đối không nội suy",
    "update field",
    "vị trí chèn",
    "khung chèn",
)

COUNT_10_CA_RE = re.compile(r"\b10\s+ca\b", re.IGNORECASE)
ABBREV_RE = re.compile(
    r"\b(?:Rev|typ|min|max|Ltd|Inc|Co|Oct|Jul|Feb|May|Sep)\.|v\.v\."
)
VIET_DIACRITIC_RE = re.compile(r"[À-ỹ]")


def run_font_names(run):
    names = set()
    if run.font is not None and run.font.name:
        names.add(run.font.name)
    rpr = run._element.rPr
    if rpr is not None and rpr.rFonts is not None:
        for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            value = rpr.rFonts.get(qn(attr))
            if value:
                names.add(value)
    return names


def is_mono_run(run):
    return any("consolas" in name.lower() for name in run_font_names(run))


def para_shading_fill(paragraph):
    ppr = paragraph._p.pPr
    if ppr is None:
        return ""
    shd = ppr.find(qn("w:shd"))
    if shd is None:
        return ""
    return (shd.get(qn("w:fill")) or "").upper()


def para_filtered_text(paragraph):
    parts = []
    for run in paragraph.runs:
        if is_mono_run(run):
            parts.append("\x00")
        else:
            parts.append(run.text)
    return "".join(parts)


def para_is_code(paragraph):
    if para_shading_fill(paragraph) == "F4F6F9":
        return True
    total = 0
    mono = 0
    for run in paragraph.runs:
        count = len("".join(run.text.split()))
        if count == 0:
            continue
        total += count
        if is_mono_run(run):
            mono += count
    return total > 0 and mono / total >= 0.5


def para_style_name(paragraph):
    return paragraph.style.name if paragraph.style is not None else ""


def snippet_of(text, limit=80):
    flat = " ".join(text.split())
    if len(flat) <= limit:
        return flat
    return flat[: limit - 3] + "..."


def protect_sentences(text):
    text = re.sub(r"(?<=\d)\.(?=\d)", "\u0001", text)
    return ABBREV_RE.sub(lambda m: m.group(0).replace(".", "\u0001"), text)


def split_sentences(text):
    protected = protect_sentences(text)
    parts = re.split(r"(?<=[.!?])\s+", protected)
    return [part.replace("\u0001", ".").strip() for part in parts if part.strip()]


def count_tieng(sentence):
    return sum(1 for token in sentence.split() if re.search(r"\w", token))


parser = argparse.ArgumentParser(description="Verify the generated Word report.")
parser.add_argument(
    "--path",
    default=str(DEFAULT_PATH),
    help=f"path to the .docx file (default: {DEFAULT_PATH})",
)
args = parser.parse_args()
docx_path = Path(args.path)

print(f"verify_docx: {docx_path}")

if not docx_path.is_file():
    print(f"FAIL: file not found: {docx_path}")
    sys.exit(1)

size_bytes = docx_path.stat().st_size
if size_bytes <= MIN_SIZE_BYTES:
    print(
        f"FAIL: file too small: {size_bytes} bytes "
        f"(must be > {MIN_SIZE_BYTES} bytes)"
    )
    sys.exit(1)

try:
    doc = Document(str(docx_path))
except Exception as exc:
    print(f"FAIL: cannot open as valid docx: {exc}")
    sys.exit(1)

failures = []

print("== Stats ==")
print(f"File size: {size_bytes} bytes ({size_bytes / 1024:.1f} KB)")

paragraphs = doc.paragraphs
print(f"Total paragraphs: {len(paragraphs)}")

heading_counts = {"Heading 1": 0, "Heading 2": 0, "Heading 3": 0}
for para in paragraphs:
    style_name = para.style.name if para.style is not None else ""
    if style_name in heading_counts:
        heading_counts[style_name] += 1
print(f"Heading 1 count: {heading_counts['Heading 1']}")
print(f"Heading 2 count: {heading_counts['Heading 2']}")
print(f"Heading 3 count: {heading_counts['Heading 3']}")

print(f"Table count: {len(doc.tables)}")
inline_shapes = len(doc.inline_shapes)
print(f"Embedded inline shapes: {inline_shapes}")

unique_cells = []
for t_idx, table in enumerate(doc.tables):
    seen_tc = set()
    for r_idx, row in enumerate(table.rows):
        for c_idx, cell in enumerate(row.cells):
            if cell._tc in seen_tc:
                continue
            seen_tc.add(cell._tc)
            unique_cells.append((t_idx, r_idx, c_idx, cell))

all_para_targets = [(f"P[{i}]", para) for i, para in enumerate(paragraphs)]
for t_idx, r_idx, c_idx, cell in unique_cells:
    for para in cell.paragraphs:
        all_para_targets.append((f"T[{t_idx}]R[{r_idx}]C[{c_idx}]", para))

all_text_pieces = [para.text for _, para in all_para_targets]
word_count = sum(len(text.split()) for text in all_text_pieces)
print(f"Approx. word count: {word_count}")

print("== Content checks ==")
normalized_text = re.sub(r"\s+", " ", "\n".join(all_text_pieces)).lower()

for n in range(1, 6):
    if f"chương {n}" not in normalized_text:
        failures.append(f"missing chapter: CHƯƠNG {n}")

for label in ("TÀI LIỆU THAM KHẢO", "PHỤ LỤC"):
    if label.lower() not in normalized_text:
        failures.append(f"missing section: {label}")

leak_count = 0
for location, para in all_para_targets:
    text = para.text
    if not text.strip():
        continue
    snippet = snippet_of(text)
    for token, pattern in LEAK_PATTERNS:
        if pattern.search(text):
            failures.append(
                f"raw markdown token '{token}' at {location}: {snippet}"
            )
            leak_count += 1
print(f"Raw markdown leaks found: {leak_count}")

latex_count = 0
for location, para in all_para_targets:
    text = para_filtered_text(para)
    if not text.strip():
        continue
    snippet = snippet_of(text.replace("\x00", " "))
    for name, pattern in LATEX_PATTERNS:
        if pattern.search(text):
            failures.append(
                f"leaked LaTeX token '{name}' at {location}: {snippet}"
            )
            latex_count += 1
    drive_spans = [
        (match.start(), match.end()) for match in DRIVE_PATH_RE.finditer(text)
    ]
    for match in STRAY_BACKSLASH_RE.finditer(text):
        pos = match.start()
        if any(start <= pos < end for start, end in drive_spans):
            continue
        if text[pos + 1 : pos + 2] in ("\n", "\r"):
            continue
        failures.append(f"stray backslash at {location}: {snippet}")
        latex_count += 1
        break
print(f"Leaked LaTeX tokens found: {latex_count}")

trace_count = 0
for location, para in all_para_targets:
    text = para.text
    if not text.strip():
        continue
    flat = " ".join(text.split())
    lowered = flat.lower()
    snippet = snippet_of(flat)
    for token in TRACE_TOKENS:
        if token in lowered:
            failures.append(
                f"process-trace leak '{token}' at {location}: {snippet}"
            )
            trace_count += 1
print(f"Process-trace leaks found: {trace_count}")

count_10_ca = 0
for location, para in all_para_targets:
    text = para.text
    if not text.strip():
        continue
    if COUNT_10_CA_RE.search(" ".join(text.split())):
        failures.append(
            f"inconsistent '10 ca' count at {location}: {snippet_of(text)}"
        )
        count_10_ca += 1
print(f"'10 ca' count leaks found: {count_10_ca}")

if inline_shapes < 6:
    failures.append(
        f"inline shapes {inline_shapes} < 6 (expected fig_00_mcu_hbridge_block, "
        f"fig_00_pwm_encoder_waveforms, fig_01..fig_04)"
    )

print("== Prose sentence lengths ==")
in_refs = False
warn_count = 0
for i, para in enumerate(paragraphs):
    raw = para.text
    if not raw.strip():
        continue
    norm = " ".join(raw.split())
    upper = norm.upper()
    style_low = para_style_name(para).lower()
    if style_low.startswith("heading 1"):
        if "TÀI LIỆU THAM KHẢO" in upper:
            in_refs = True
            continue
        if "PHỤ LỤC" in upper:
            in_refs = False
            continue
    if in_refs:
        continue
    if (
        style_low.startswith("heading")
        or "toc" in style_low
        or "caption" in style_low
    ):
        continue
    if para_is_code(para):
        continue
    if re.match(r"^\[\d+\]\s", norm):
        continue
    if re.match(r"^(Bảng|Hình)\s+\d+(?:\.\d+)*\s*[:.]", norm):
        continue
    if re.search(r"\(\d+\.\d+\)\s*$", norm) and not VIET_DIACRITIC_RE.search(norm):
        continue
    line = re.sub(r"^\d+\.\s+", "", norm)
    for sentence in split_sentences(line):
        tieng = count_tieng(sentence)
        if tieng > 50:
            print(
                f"WARN: sentence {tieng} tiếng at P[{i}]: {snippet_of(sentence)}"
            )
            warn_count += 1
        if tieng > 55:
            failures.append(
                f"sentence too long ({tieng} tiếng) at P[{i}]: "
                f"{snippet_of(sentence)}"
            )
print(f"Long sentence warnings: {warn_count}")

print("== Page setup ==")
if not doc.sections:
    failures.append("document has no sections")
for idx, sec in enumerate(doc.sections, start=1):
    pw = sec.page_width.cm if sec.page_width is not None else None
    ph = sec.page_height.cm if sec.page_height is not None else None
    left = sec.left_margin.cm if sec.left_margin is not None else None
    top = sec.top_margin.cm if sec.top_margin is not None else None
    right = sec.right_margin.cm if sec.right_margin is not None else None
    bottom = sec.bottom_margin.cm if sec.bottom_margin is not None else None

    pw_text = f"{pw:.2f}" if pw is not None else "unset"
    ph_text = f"{ph:.2f}" if ph is not None else "unset"
    left_text = f"{left:.2f}" if left is not None else "unset"
    top_text = f"{top:.2f}" if top is not None else "unset"
    right_text = f"{right:.2f}" if right is not None else "unset"
    bottom_text = f"{bottom:.2f}" if bottom is not None else "unset"

    print(
        f"Section {idx}: page {pw_text} x {ph_text} cm, "
        f"margins L={left_text} T={top_text} R={right_text} B={bottom_text} cm"
    )

    checks = (
        ("width", pw, PAGE_WIDTH_CM),
        ("height", ph, PAGE_HEIGHT_CM),
        ("left margin", left, LEFT_MARGIN_CM),
        ("top margin", top, TOP_MARGIN_CM),
        ("right margin", right, RIGHT_MARGIN_CM),
        ("bottom margin", bottom, BOTTOM_MARGIN_CM),
    )
    for name, actual, expected in checks:
        if actual is None:
            failures.append(f"section {idx}: {name} is unset")
        elif abs(actual - expected) > TOLERANCE_CM:
            failures.append(
                f"section {idx}: {name} {actual:.2f} cm "
                f"(expected {expected} cm +/- {TOLERANCE_CM} cm)"
            )

if failures:
    print("== Failures ==")
    for failure in failures:
        print(f"FAIL: {failure}")
    print(f"FAIL: {len(failures)} check(s) failed")
    sys.exit(1)

print("PASS: all checks passed")
sys.exit(0)
