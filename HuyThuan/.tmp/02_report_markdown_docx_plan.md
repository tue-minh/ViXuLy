# Plan 02: Báo cáo đồ án ATmega8 điều khiển động cơ DC (Markdown & Word .docx)

## Objective
Tạo bộ tài liệu báo cáo đồ án hoàn chỉnh định dạng Markdown (`report/`) và xuất file Word chuẩn trình bày học thuật Việt Nam (`report/BAO_CAO_TONG_HOP.docx`) dựa trên dữ liệu đã kiểm chứng từ `hardware/` và `firmware/`, kèm 4 hình minh họa kỹ thuật sinh bằng `matplotlib`.

## Verified Context
- **Workspace root:** `c:\Users\nguye\OneDrive\Desktop\ViXuLy\HuyThuan`
- **Read-only sources (CẤM CHỈNH SỬA):**
  - `hardware/hardware.kicad_sch`
  - `hardware/hardware.kicad_pcb` (2 lớp `F.Cu`, `B.Cu`, 85,00 mm × 85,68 mm, 44 footprints, 415 tracks, 64 vias)
  - `hardware/HuyThuan_Gerber/HuyThuan.zip`
  - `firmware/platformio.ini` (ATmega8, MiniCore, 8 MHz, COM15, `stk500v1` 19200 bps)
  - `firmware/include/{config.h, motor_control.h, buttons.h, lcd_i2c.h, uart_cli.h}`
  - `firmware/src/{main.cpp, motor_control.cpp, buttons.cpp, lcd_i2c.cpp, uart_cli.cpp}`
  - `.tmp/01_edited_atmega8_motor_firmware.md` (Flash 4068/7680 B = 53,0%, RAM 156/1024 B = 15,2%, 0 cảnh báo)
- **Approved preferences:**
  - Loại báo cáo: Báo cáo Đồ án môn học / Báo cáo kỹ thuật đầy đủ (5 chương, ~25–35 trang Word).
  - Chương 4: Chưa có số liệu đo/ảnh mạch thực tế → sinh 4 biểu đồ/sơ đồ kỹ thuật vào `report/figures/`, chèn thẻ `[cần số liệu: ...]` và khung chèn ảnh mạch KiCad/thực tế.
  - Định dạng Word: A4, lề trái 3,0 cm / trên 2,0 cm / phải 2,0 cm / dưới 2,0 cm, Times New Roman 13 pt, giãn dòng 1,35, trích dẫn IEEE.
  - Trang bìa: Placeholder `[TÊN TRƯỜNG]`, `[TÊN KHOA]`, `[TÊN MÔN HỌC]`, `[Họ và tên sinh viên / MSSV]`, `[Giảng viên hướng dẫn]`, `[Tháng/Năm]`.

## Allowed Files (Scope Lock — Disjoint)
- **P1 (`claude-code` Level 1: `--model sonnet --effort high`):**
  - `tools/generate_figures.py`
  - `tools/md_to_docx.py`
- **P2 (`command-code` Level 2: `deepseek/deepseek-v4.1-flash --effort high`):**
  - `tools/verify_docx.py`
- **P2 (`command-code` Level 1: `reflection/beam-contributor:free --effort high`):**
  - `.tmp/02_edited_report_markdown_docx.md` (Step 5 changelog)
- **Academic Subagents (strictly inside `report/`):**
  - `academic-architect`: `report/00_shared_registry.md`
  - `academic-researcher`: `report/00_evidence_pack.md`
  - `academic-writer` #1: `report/02_co_so_ly_thuyet.md`
  - `academic-writer` #2: `report/03_thiet_ke_he_thong.md`
  - `academic-writer` #3: `report/04_trien_khai_va_danh_gia.md`, `report/05_ket_luan.md`
  - `academic-writer` #4: `report/01_mo_dau.md`
  - Orchestrator assembly: `report/BAO_CAO_TONG_HOP.md`
  - Generated artifacts: `report/figures/*.png`, `report/BAO_CAO_TONG_HOP.docx`
- **Forbidden:** Tuyệt đối KHÔNG sửa `hardware/`, `firmware/`, `.tmp/01_*`.

## Constraints
- **Zero Hallucination:** Chỉ dùng thông số phần cứng/phần mềm đã kiểm chứng và tài liệu datasheet có nguồn xác thực; số liệu đo thực nghiệm chưa có phải gắn `[cần số liệu: ...]`.
- **Anti-AI-Slop:** Code Python phẳng, gọn, dễ đọc; văn phong học thuật tiếng Việt tự nhiên, súc tích, không sáo rỗng.
- **Git Protection:** Không `git commit`, không `git push`, không lệnh git phá hủy. Không xóa file trong `.tmp/`.

## Atomic Tasks
- [ ] `[P2: command-code Level 1]` Git pre-flight (`git status --porcelain`, `git fetch`).
- [ ] `[Orchestrator]` Cài `python-docx` nếu thiếu.
- [ ] `[academic-architect]` Viết `report/00_shared_registry.md`.
- [ ] `[academic-researcher]` Viết `report/00_evidence_pack.md`.
- [ ] `[P1: claude-code Level 1]` Viết `tools/generate_figures.py` (4 PNG 300 DPI trong `report/figures/`).
- [ ] `[P1: claude-code Level 1]` Viết `tools/md_to_docx.py` (xuất `report/BAO_CAO_TONG_HOP.docx` đúng chuẩn A4/TNR 13pt/lề 3-2-2-2).
- [ ] `[P2: command-code Level 2]` Viết `tools/verify_docx.py` (kiểm tra cấu trúc `.docx`, không còn markdown thô, exit 0).
- [ ] `[academic-writer x4]` Viết `report/02..05`, sau đó `report/01_mo_dau.md` và ghép `report/BAO_CAO_TONG_HOP.md`.
- [ ] `[academic-reviewer]` Kiểm định 6 cổng QA trên `report/BAO_CAO_TONG_HOP.md` (sửa lỗi CRITICAL/MAJOR tối đa 2 vòng).
- [ ] `[Orchestrator]` Chạy `generate_figures.py` → `md_to_docx.py` → `verify_docx.py` và kiểm tra `git status --porcelain`.
- [ ] `[P2: command-code Level 1]` Viết changelog tiếng Việt `.tmp/02_edited_report_markdown_docx.md`.

## Verification Checklist
- `python tools/generate_figures.py` → 4 file PNG không rỗng trong `report/figures/` (`fig_01_system_block.png`, `fig_02_firmware_flow.png`, `fig_03_mode_state_machine.png`, `fig_04_memory_usage.png`).
- `python tools/md_to_docx.py` → tạo `report/BAO_CAO_TONG_HOP.docx` không rỗng.
- `python tools/verify_docx.py` → exit code `0`, đủ 5 chương, có ảnh nhúng, có bảng, không còn token markdown thô (`**`, `###`, `` ``` ``).
- `git status --porcelain` → không có file nào trong `hardware/` hoặc `firmware/` bị sửa đổi ngoài trạng thái ban đầu.
