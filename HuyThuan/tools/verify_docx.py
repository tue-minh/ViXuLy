#!/usr/bin/env python3
"""Verify the generated Word report (report/BAO_CAO_TONG_HOP.docx)."""

import argparse
import re
import sys
from pathlib import Path

from docx import Document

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

all_text_pieces = [p.text for p in paragraphs]
for _, _, _, cell in unique_cells:
    for p in cell.paragraphs:
        all_text_pieces.append(p.text)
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

check_targets = [(f"P[{i}]", p.text) for i, p in enumerate(paragraphs)]
for t_idx, r_idx, c_idx, cell in unique_cells:
    for p in cell.paragraphs:
        check_targets.append((f"T[{t_idx}]R[{r_idx}]C[{c_idx}]", p.text))

leak_count = 0
for location, text in check_targets:
    if not text.strip():
        continue
    flat = " ".join(text.split())
    snippet = flat if len(flat) <= 80 else flat[:77] + "..."
    for token, pattern in LEAK_PATTERNS:
        if pattern.search(text):
            failures.append(
                f"raw markdown token '{token}' at {location}: {snippet}"
            )
            leak_count += 1
print(f"Raw markdown leaks found: {leak_count}")

if inline_shapes < 4:
    failures.append(
        f"inline shapes {inline_shapes} < 4 (expected fig_01..fig_04)"
    )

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
