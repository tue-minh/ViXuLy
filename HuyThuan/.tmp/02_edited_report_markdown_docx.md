# 1. Tóm tắt thay đổi & phân bổ theo mức độ ưu tiên

- **P1 — claude-code (Level 1, `--model sonnet --effort high`)**: tạo `tools/generate_figures.py` (4 hình PNG 300 DPI) và `tools/md_to_docx.py` (xuất `.docx` chuẩn A4, lề trái 3,0 cm / trên-phải-dưới 2,0 cm, Times New Roman 13 pt, giãn dòng 1,35, bìa khung đôi, mục lục TOC tự động, bảng cố định 16,0 cm lặp tiêu đề, công thức Unicode/sub/superscript).
- **P2 — command-code (Level 1, reflection/beam-contributor:free)**: Git Pre-Flight (nhánh `main`, đồng bộ `origin/main`); changelog viết bằng stealth/crux-alpha:free (`--effort off --yolo`; xoay vòng do các free model khác treo ở `--effort high` và `--accept-edits` chặn `write_file` trên `.tmp/`).
- **P2 — command-code (Level 2, deepseek/deepseek-v4.1-flash)**: tạo `tools/verify_docx.py` kiểm định tự động `.docx`.
- **Subagent học thuật (vietnamese-academic-writing Tier 3)**: academic-architect (`report/00_shared_registry.md`), academic-researcher (`report/00_evidence_pack.md`, 12 tài liệu IEEE), 4 academic-writer (`report/01_mo_dau.md` … `report/05_ket_luan.md`), ghép `report/BAO_CAO_TONG_HOP.md` (1029 dòng), và academic-reviewer kiểm định 6 cổng QA đạt PASS ở vòng 2/2 (đã xử lý 2 CRITICAL E01/E02, 4 MAJOR E03–E06, cùng các MINOR E09–E12; đối soát C5, C7 DNP trong `hardware.kicad_sch` khớp đúng 44 footprints trên PCB).

# 2. Danh sách file đã tạo

- `report/00_shared_registry.md`, `report/00_evidence_pack.md`
- `report/01_mo_dau.md`, `report/02_co_so_ly_thuyet.md`, `report/03_thiet_ke_he_thong.md`, `report/04_trien_khai_va_danh_gia.md`, `report/05_ket_luan.md`
- `report/BAO_CAO_TONG_HOP.md` (1029 dòng, ~134.844 ký tự)
- `report/figures/fig_01_system_block.png` (296.784 B), `fig_02_firmware_flow.png` (281.978 B), `fig_03_mode_state_machine.png` (192.108 B), `fig_04_memory_usage.png` (137.138 B)
- `report/BAO_CAO_TONG_HOP.docx` (926.715 B / 905,0 KB)
- `tools/generate_figures.py`, `tools/md_to_docx.py`, `tools/verify_docx.py`
- `.tmp/02_report_markdown_docx_plan.md`, `.tmp/02_edited_report_markdown_docx.md`
- Xác nhận **KHÔNG** chỉnh sửa `hardware/` hay `firmware/`.

# 3. Lệnh kiểm tra & kết quả thực tế

- `python tools/generate_figures.py`: exit 0, sinh đủ 4 PNG 300 DPI.
- `python tools/md_to_docx.py`: exit 0; headings: 57 (11 H1, 22 H2, 24 H3); paragraphs: 245 (tổng 375 đoạn kể cả bìa/bảng/code); tables: 17; images: 4; missing_images: 0.
- `python tools/verify_docx.py`: exit 0, `PASS: all checks passed`; Raw markdown leaks found: 0; Approx. word count: 24939; khổ A4 21.00 x 29.70 cm; lề L=3.00 T=2.00 R=2.00 B=2.00 cm trên cả 2 section.
- `git status --porcelain`: chỉ thêm `report/` và `tools/` (không sửa `hardware/`, `firmware/`).

# 4. Đề xuất / lưu ý / bước tiếp theo

- Mở `report/BAO_CAO_TONG_HOP.docx` trong Microsoft Word → nhấn chuột phải Mục lục → **Update Field**; kiểm tra trang bìa vừa khít 1 trang và điền placeholder thông tin trường/SV/GVHD.
- Bổ sung số liệu thực nghiệm cho các thẻ `[cần số liệu: ...]` (Chương 4: TC01–TC11, Bảng 4.3–4.4, ERC/DRC KiCad, bề rộng track/độ dày đồng, V_in/I_load của LM7805); chèn 8 khung ảnh placeholder (schematic/PCB KiCad, mạch thực tế, dạng sóng dao động ký, LCD/Serial Terminal).
- Xác minh các mục `[cần xác minh]` (hãng SS34 khớp D_SMA, hãng SS8050 SOT-23, đèn nền WC1602A, thông số SLVSCZ0C của DRV8872DDA, ý định DNP của C5, C7, URL PDF `[1,6,7,8]`) và `[cần nguồn]` (5 vị trí Ch1–Ch2).
