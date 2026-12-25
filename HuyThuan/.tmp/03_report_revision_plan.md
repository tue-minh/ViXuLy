# Plan 03: Chỉnh sửa toàn diện Báo cáo Đồ án (`BAO_CAO_TONG_HOP.md` & `BAO_CAO_TONG_HOP.docx`)

## Objective
Chỉnh sửa hành văn, cấu trúc, độ chính xác kỹ thuật và tính logic của bộ báo cáo (`report/01..05*.md`, `report/BAO_CAO_TONG_HOP.md`, `report/BAO_CAO_TONG_HOP.docx`) dựa trên dữ liệu đã kiểm chứng trực tiếp từ `hardware/` và `firmware/`, đồng thời nâng cấp `tools/generate_figures.py`, `tools/md_to_docx.py` và `tools/verify_docx.py` để loại bỏ lỗi render LaTeX, câu quá 50 tiếng, lặp công thức, mâu thuẫn số đếm và dấu vết quy trình.

## Verified Context (Nguồn chuẩn duy nhất — đã kiểm chứng trực tiếp trên đĩa)

### 1. Phần cứng (`hardware/hardware.kicad_pcb`, `hardware/hardware.kicad_sch`)
- PCB 2 lớp (`F.Cu`, `B.Cu`): `85,00 mm × 85,68 mm`; **44 dấu chân linh kiện (footprints)**; **415 đoạn mạch (segments)**; **64 lỗ xuyên (vias)**; gói Gerber: `hardware/HuyThuan_Gerber/HuyThuan.zip`.
- Độ rộng đường mạch thực tế trên PCB: `0,4 mm` (303 đoạn tín hiệu), `1,0 mm` (107 đoạn nguồn/GND), `2,0 mm` (5 đoạn đường công suất chính). *(Chưa có độ dày đồng gia công và báo cáo ERC/DRC.)*
- Tụ `C5`, `C7` (10 µF, 0603): đánh dấu `DNP` (`in_bom no`, `on_board no`), không lắp trên PCB.
- Phân bổ chính xác 6 tụ `100 nF`: `C3, C4, C10` (`+5V` ↔ `GND`); `C11` (`VCC` ↔ `GND`); `C6` (`ADC0` ↔ `GND`, lọc RC cho `RV1`); **`C8` (`Net-(U1-AREF)` ↔ `GND`, lọc chân tham chiếu `AREF` của `U1`)**.
- Phân bổ chính xác 4 LED và 2 mảng điện trở:
  - `D1`: Anode `+5V`, Cathode → `RN1` (1 kΩ) → `GND` (LED báo nguồn `+5V`).
  - `D2`: Anode `PD5` (`Run_Backward`), Cathode → `RN2` (4,7 kΩ) → `GND` (LED báo nhấn `BACK`).
  - `D3`: Anode `PD6` (`Stop`), Cathode → `RN2` (4,7 kΩ) → `GND` (LED báo nhấn `STOP`).
  - `D4`: Anode `PD7` (`Run_Forward`), Cathode → `RN2` (4,7 kΩ) → `GND` (LED báo nhấn `FWD`).
  - `RN1` (`4×1 kΩ`, `R_Array_Convex_4x0603`): 1 nhánh hạn dòng `D1`, 3 nhánh kéo xuống `GND` cho `PD7`, `PD6`, `PD5`.
  - `RN2` (`4×4,7 kΩ`, `R_Array_Convex_4x0603`): 3 nhánh hạn dòng `D4`, `D3`, `D2` xuống `GND`; 1 nhánh (chân 4–5) bỏ trống.
- Phân bổ chính xác điện trở kéo lên:
  - `R3` (4,7 kΩ): kéo lên `SCL` (`PC5`).
  - `R5` (4,7 kΩ): kéo lên `SDA` (`PC4`).
  - `R8` (4,7 kΩ): kéo lên `INT0` (`PD2`).
  - `R7` (4,7 kΩ): kéo lên `INT1` (`PD3`).
  - `R6` (10 kΩ): kéo lên `~FAULT` (`PD4`).
  - `R4` (10 kΩ): kéo lên `NRST` (`PC6`).
  - `R2` (4,7 kΩ): kéo lên `P3` (`PCF8574T`), cấp dòng nền $I_B \approx (5 - 0,7)/4700 \approx 0,91\text{ mA}$ cho `Q1` (`SS8050`, 1-B: `P3`, 2-E: `GND`, 3-C: `K` của `DS1.16`).
- Cầu hàn (`SolderJumper-2_..._Open`) và đầu nối `J5`:
  - `JP1` (mở mặc định): `+5V` ↔ `R1` (100 Ω) → `DS1.15` (`A`, cực dương đèn nền LCD). **Phải hàn chập `JP1` khi lắp để bật đèn nền LCD.**
  - `JP2` (mở mặc định): `+5V` ↔ chân 5 của `J5` (`Debug_ISP`). Mở mặc định để cách ly nguồn khi nạp ngoài, tránh xung đột nguồn với `J4`.
  - `J5` (`Debug_ISP`, 2×3): `1:GND, 2:NRST, 3:MOSI, 4:SCK, 5:Net-(J5-Pin_5) [qua JP2→+5V], 6:MISO` — thứ tự chân tùy chỉnh, khác chuẩn AVR ISP 6 chân, cần đối chiếu kỹ dây nạp.
- Ký hiệu nút nhấn trên PCB: `Run_Forward`, `Stop`, `Run_Backward`, `NRST_SW` (thống nhất dùng đúng ký hiệu này, bỏ hậu tố `1`).
- Kết nối `U4` (`DRV8872DDA`): chân 1, 7, 9 (`PowerPAD`): `GND`; chân 2 (`IN2`): `TIM1_B` (`PB2/OC1B`); chân 3 (`IN1`): `TIM1_A` (`PB1/OC1A`); chân 4 (`nFAULT`): `PD4`; chân 5 (`VM`): `VCC`; chân 6 (`OUT1`): `M1`; chân 8 (`OUT2`): `M2`.

### 2. Phần mềm (`firmware/`)
- `POT_DEADBAND_PCT = 2` định nghĩa tại `firmware/src/motor_control.cpp` (dòng 5), **không phải** trong `config.h`.
- Tài nguyên biên dịch: Flash `4068 / 7680 B (53,0%)`, SRAM `156 / 1024 B (15,2%)`, `0` cảnh báo, không có `String`/`float`/`double`/`<Wire.h>`.
- **Ghép số thời gian & bảo vệ (`~FAULT` vs `loop()`):** `uart_tx_byte()` chờ cờ `UDRE` tốn ~39–45 ms mỗi dòng log 9600 bps; `lcd_i2c_update()` tốn ~27 ms khi nội dung đổi; tại bội chung 1000 ms, một vòng `loop()` có thể chặn tối đa ~66–72 ms. Trong khi đó, thời gian tự thử lại quá dòng `OCP` của `DRV8872DDA` là $t_{\text{RETRY}} \approx 3\text{ ms}$. Do đó việc thăm dò `PD4` trong `loop()` bắt chắc các lỗi kéo dài (`UVLO`, `TSD`, kẹt trục liên tục), nhưng **có thể bỏ sót xung `OCP` thoáng qua (~3 ms)** nếu trùng khung truyền UART/LCD.
- Tổng số ca kiểm thử thống nhất: **11 ca (`TC01`–`TC11`)** ở mọi chương.

## Quy ước đánh số thống nhất giữa các chương
- **Công thức:**
  - Chương 2 (nơi trình bày chính duy nhất): `(2.1)` PWM `U_tb`, `(2.2)` `f_PWM`, `(2.3)` `RPM`, `(2.4)` lọc EMA dịch bit, `(2.5)` `f_SCL`, `(2.6)` `R_p(min)/R_p(max)`, `(2.7)` `UBRR`, `(2.8)` `P_d` (`LM7805`), `(2.9)` `P_D` (`SS34`).
  - Chương 3 (không lặp lại công thức Chương 2, chỉ dẫn `(xem mục 2.x)`): `(3.1)` điều kiện `C_b ≤ 251 pF`, `(3.2)` dòng đèn nền `I_BL`, `(3.3)` quy đổi `OCR`, `(3.4)` cập nhật bộ tích lũy `pot_acc` và `adc[k]`, `(3.5)` thời gian tăng tốc `t_ramp`.
  - Chương 4: `(4.1)` sai số tương đối `δ` giữa `RPM_đo` và `RPM_chuẩn`.
- **Hình vẽ (8 hình — 6 ảnh PNG thật + 2 khung? Không: 6 ảnh thật cho 2.1, 2.2, 3.1, 3.5, 3.6, 4.1; 3 hình KiCad 3.2, 3.3, 3.4 và 3 hình thực nghiệm 4.2, 4.3, 4.4 là mục chờ ảnh thiết kế/đo kiểm):**
  - `Hình 2.1`: `figures/fig_00_mcu_hbridge_block.png` (Sơ đồ khối ngoại vi ATmega8L-8P & DRV8872DDA)
  - `Hình 2.2`: `figures/fig_00_pwm_encoder_waveforms.png` (Dạng sóng PWM 31,25 kHz & xung Encoder A/B lệch pha 90°)
  - `Hình 3.1`: `figures/fig_01_system_block.png` (Sơ đồ khối tổng thể hệ thống)
  - `Hình 3.2`: Sơ đồ nguyên lý KiCad (chờ xuất ảnh từ `hardware/hardware.kicad_sch`)
  - `Hình 3.3`: Bố trí mạch in PCB 2 lớp (chờ xuất ảnh từ `hardware/hardware.kicad_pcb`)
  - `Hình 3.4`: Mô hình 3D bo mạch PCB (chờ xuất ảnh từ KiCad 3D Viewer)
  - `Hình 3.5`: `figures/fig_02_firmware_flow.png` (Lưu đồ thuật toán vòng lặp không chặn)
  - `Hình 3.6`: `figures/fig_03_mode_state_machine.png` (Sơ đồ máy trạng thái chế độ hoạt động và xử lý lỗi)
  - `Hình 4.1`: `figures/fig_04_memory_usage.png` (Phân bổ Flash và SRAM trên ATmega8L-8P)
  - `Hình 4.2`: Bo mạch PCB thực tế sau hàn lắp và đấu nối (chờ ảnh đo kiểm)
  - `Hình 4.3`: Dạng sóng PWM thực tế tại `OC1A`/`OC1B` (chờ ảnh dao động ký)
  - `Hình 4.4`: Giao diện Serial Terminal và LCD 16×2 vận hành thực tế (chờ ảnh đo kiểm)
- **Bảng biểu:**
  - `Bảng 1.1`: Bảng yêu cầu kỹ thuật định lượng của hệ thống (Mục 1.2)
  - `Bảng 2.1`: Bảng chân trị điều khiển mạch cầu H DRV8872DDA (Mục 2.1.2)
  - `Bảng 2.2`: Cơ chế bảo vệ phần cứng tích hợp trên DRV8872DDA (Mục 2.1.2)
  - `Bảng 2.3`: So sánh giải mã Encoder 1× và 4× (Mục 2.2.2)
  - `Bảng 2.4`: Tổng hợp thông số kỹ thuật và lưu ý thiết kế các linh kiện chính (Mục 2.5)
  - `Bảng 3.1`: So sánh các phương án thiết kế chính theo yêu cầu kỹ thuật (Mục 3.1)
  - `Bảng 3.2`: Phân bổ toàn bộ 28 chân `U1` (`ATmega8L-8P`, PDIP-28) (Mục 3.1)
  - `Bảng 3.3`: Tóm tắt các khối mạch nguyên lý và linh kiện chính (Mục 3.2.6)
  - `Bảng 3.4`: Tập lệnh giao diện dòng lệnh UART CLI (Mục 3.4.5)
  - `Bảng 3.5`: Bảng định thời tác vụ `millis()` và ánh xạ cấu hình firmware (Mục 3.4.6)
  - `Bảng 4.1`: Kết quả biên dịch firmware và kiểm tra tài nguyên (Mục 4.1)
  - `Bảng 4.2`: Kịch bản kiểm thử chức năng 11 ca `TC01`–`TC11` (Mục 4.2)
  - `Bảng A.1`: Danh mục linh kiện (BOM) đầy đủ 44 linh kiện (Phụ lục A)
  - `Bảng B.1`: Ánh xạ thanh ghi ATmega8L-8P sử dụng trực tiếp trong firmware (Phụ lục B)
  - `Bảng C.1`: Phiếu ghi kết quả đo đặc tính PWM và tốc độ theo chu kỳ nhiệm vụ (Phụ lục C)
  - `Bảng C.2`: Phiếu ghi kết quả kiểm thử dòng tải, nhiệt độ IC và sai số đo tốc độ (Phụ lục C)

## Allowed Files (Scope Lock — Disjoint)
- **Đợt A:**
  - `[P1: claude-code Level 1]`: `tools/md_to_docx.py`, `tools/generate_figures.py`, `report/03_thiet_ke_he_thong.md`
  - `[P2: command-code Level 2]`: `tools/verify_docx.py`, `report/02_co_so_ly_thuyet.md`
- **Đợt B:**
  - `[P1: claude-code Level 1 (resume session)]`: `report/04_trien_khai_va_danh_gia.md`, `report/05_ket_luan.md`
  - `[P2: command-code Level 2]`: `report/01_mo_dau.md`
- **Bước 3 (Orchestrator):** Ghép `report/BAO_CAO_TONG_HOP.md`, sinh `report/figures/*.png`, xuất `report/BAO_CAO_TONG_HOP.docx`.
- **Bước 4:**
  - `[P2: command-code Level 1]`: `.tmp/03_edited_report_revision.md`
- **CẤM CHỈNH SỬA:** `hardware/`, `firmware/`, `.tmp/01_*`, `.tmp/02_*`.

## Constraints
- **Zero Hallucination:** Chỉ dùng thông số đã kiểm chứng từ `hardware/`, `firmware/`, `report/00_evidence_pack.md` và tài liệu `[1]`–`[12]`.
- **Trung thực & học thuật:** Không bịa số đo thực nghiệm, mỗi điểm thiếu chỉ đánh dấu `[cần ...]` **một lần** tại nơi trình bày chính. Không chèn lời bình quy trình (`placeholder`, `sinh tự động`, `tuyệt đối không nội suy`, `Update Field`).
- **Hành văn:** Câu rõ chủ thể và hành động; phần lớn câu dưới 35 tiếng; **không còn câu văn xuôi > 50 tiếng**; tối đa 1 cặp ngoặc đơn chú thích mỗi câu.
- **Anti-AI-Slop:** Code Python phẳng, gọn, tối thiểu diff; không `git commit`, không `git push`, không xóa `.tmp/`.

## Atomic Tasks
- [ ] `[P2: command-code Level 1]` Git pre-flight (`git status --porcelain`, `git fetch`).
- [ ] `[P1: claude-code Level 1]` Đợt A: Sửa `tools/md_to_docx.py`, nâng cấp `tools/generate_figures.py` (+2 hình 2.1 & 2.2), chỉnh sửa `report/03_thiet_ke_he_thong.md`.
- [ ] `[P2: command-code Level 2]` Đợt A: Nâng cấp `tools/verify_docx.py`, chỉnh sửa `report/02_co_so_ly_thuyet.md`.
- [ ] `[P1: claude-code Level 1]` Đợt B: Chỉnh sửa `report/04_trien_khai_va_danh_gia.md`, `report/05_ket_luan.md` (thêm Phụ lục C).
- [ ] `[P2: command-code Level 2]` Đợt B: Chỉnh sửa `report/01_mo_dau.md` (Tóm tắt, Danh mục, Bảng 1.1, 11 ca, Mục 1.5).
- [ ] `[Orchestrator]` Ghép `report/BAO_CAO_TONG_HOP.md`, chạy `generate_figures.py`, `md_to_docx.py`, `verify_docx.py`, kiểm tra 4 cổng.
- [ ] `[P2: command-code Level 1]` Viết changelog tiếng Việt `.tmp/03_edited_report_revision.md`.

## Verification Checklist
- `python tools/generate_figures.py` → đủ 6 file PNG không rỗng (`fig_00_mcu_hbridge_block.png`, `fig_00_pwm_encoder_waveforms.png`, `fig_01_system_block.png`, `fig_02_firmware_flow.png`, `fig_03_mode_state_machine.png`, `fig_04_memory_usage.png`).
- `python tools/md_to_docx.py` → tạo `report/BAO_CAO_TONG_HOP.docx` hợp lệ, không rỗng.
- `python tools/verify_docx.py` → exit code `0`, 0 lỗi rò LaTeX (`tag\d`, `lfloor`, `rfloor`, `frac`, `varepsilon`, `Delta[A-Za-z]`, `\` lạc), 0 dấu vết quy trình (`placeholder`, `sinh tự động`, `tuyệt đối không nội suy`, `Update Field`, `VỊ TRÍ CHÈN`, `KHUNG CHÈN`), `>= 6` ảnh nhúng, không còn `"10 ca"`, không còn câu văn xuôi `> 55` tiếng.
- `git status --porcelain` → không có file nào trong `firmware/` hoặc `hardware/` (ngoài backups ban đầu) bị sửa.
