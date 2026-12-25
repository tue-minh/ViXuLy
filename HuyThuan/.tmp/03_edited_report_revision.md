# Changelog chỉnh sửa báo cáo (Plan 03)

## 1. Tóm tắt thay đổi & phân bổ theo mức độ ưu tiên

- **P1 (claude-code, Level 1):** Sửa `tools/md_to_docx.py`, nâng cấp `tools/generate_figures.py` (+2 hình 2.1 & 2.2), chỉnh `report/03_thiet_ke_he_thong.md`, `report/04_trien_khai_va_danh_gia.md`, `report/05_ket_luan.md` (thêm Phụ lục C).
- **P2 (command-code, Level 2):** Nâng cấp `tools/verify_docx.py`, chỉnh `report/02_co_so_ly_thuyet.md`, `report/01_mo_dau.md` (Tóm tắt, Danh mục, Bảng 1.1, 11 ca, Mục 1.5).
- **Orchestrator:** Ghép `report/BAO_CAO_TONG_HOP.md`, sinh 6 PNG, xuất `report/BAO_CAO_TONG_HOP.docx`, chạy kiểm tra 4 cổng.

## 2. Danh sách file đã sửa và tạo mới

### Đã sửa
- `tools/md_to_docx.py`, `tools/generate_figures.py`, `tools/verify_docx.py`
- `report/01_mo_dau.md`, `report/02_co_so_ly_thuyet.md`, `report/03_thiet_ke_he_thong.md`, `report/04_trien_khai_va_danh_gia.md`, `report/05_ket_luan.md`
- `report/BAO_CAO_TONG_HOP.md`, `report/BAO_CAO_TONG_HOP.docx`
- `report/figures/fig_01_system_block.png`, `fig_02_firmware_flow.png`, `fig_03_mode_state_machine.png`, `fig_04_memory_usage.png`

### Tạo mới
- `report/figures/fig_00_mcu_hbridge_block.png`, `report/figures/fig_00_pwm_encoder_waveforms.png`

## 3. Lệnh kiểm tra & kết quả thực tế

- `python tools/generate_figures.py` → 6 PNG không rỗng.
- `python tools/md_to_docx.py` → `report/BAO_CAO_TONG_HOP.docx` 1.39 MB / 23220 từ / 19 bảng / 6 ảnh.
- `python tools/verify_docx.py` → PASS exit 0: 0 markdown leak, 0 LaTeX leak, 0 process-trace leak, 0 câu > 50 tiếng, 21/21 thẻ [cần ...] tô vàng, IEEE 12/12, BOM = 44.
- `git status --porcelain` → không có file nào trong `firmware/` hoặc `hardware/` (ngoài backups ban đầu) bị sửa.

## 4. Lưu ý & các bước tiếp theo để thành bản nộp

- Bản nháp chờ hoàn thiện thực nghiệm; các vị trí `[cần ...]` (21 thẻ) cần điền số đo thực tế.
- Chưa chuyển trang Word sang PDF/ảnh để kiểm tra trực quan bố cục.
- Bổ sung ảnh KiCad (Hình 3.2–3.4) và ảnh đo kiểm (Hình 4.2–4.4).
- Hoàn thiện Phụ lục C (phiếu đo PWM, tải, nhiệt độ, sai số).
- Xuất PDF cuối cùng, rà soát đánh số hình/bảng/công thức và paginated layout trước khi nộp.