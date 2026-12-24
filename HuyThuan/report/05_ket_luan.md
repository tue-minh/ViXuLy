# CHƯƠNG 5: KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

## 5.1 Kết luận

Đề tài đã hoàn thành giai đoạn thiết kế phần cứng, xây dựng firmware tối ưu cho vi điều khiển ATmega8L-8P và kiểm chứng tĩnh mã nguồn; tuy nhiên, việc hàn lắp, đo đạc dạng sóng và thử tải thực tế vẫn đang chờ triển khai theo bộ kịch bản kiểm thử ở Chương 4. Đối chiếu trực tiếp với năm mục tiêu cụ thể `MT1`–`MT5` đã đề ra, kết quả đạt được như sau:

- **`MT1` — Thiết kế mạch nguyên lý và mạch in PCB 2 lớp trên KiCad:** **Hoàn thành ở mức thiết kế và xuất file sản xuất.** Bộ thiết kế gồm sơ đồ nguyên lý (`hardware/hardware.kicad_sch`), mạch in hai lớp (`hardware/hardware.kicad_pcb`, kích thước 85,00 mm × 85,68 mm, 44 dấu chân linh kiện lắp trên bo mạch, 415 đường mạch, 64 lỗ xuyên) và gói tệp Gerber `hardware/HuyThuan_Gerber/HuyThuan.zip`. *Phần còn chờ:* kiểm tra báo cáo ERC/DRC chính thức, hàn lắp bo mạch, đối chiếu hãng sản xuất của `SS34` (gói `SMA`) và `SS8050` (`SOT-23`), cùng ảnh chụp mạch thực tế (Hình 4.2).
- **`MT2` — Điều khiển động cơ DC bằng PWM 31,25 kHz, đảo chiều, tăng/giảm tốc mượt và hai chế độ hoạt động:** **Hoàn thành phần logic firmware.** Mã nguồn cấu hình Timer1 chế độ Fast PWM 8-bit (`OC1A`/`OC1B`) đạt tần số danh định 31,25 kHz, chế độ thả trôi (coast) khi chu kỳ nhiệm vụ bằng 0%, thuật toán ramp ±2% mỗi 50 ms (tăng từ 0% đến 100% trong 2,5 s), và chuyển đổi bảo toàn tốc độ ngõ ra (bumpless transfer) giữa `MODE_POT` và `MODE_BTN`. *Phần còn chờ:* đo dạng sóng PWM thực tế bằng dao động ký (Hình 4.3) và kiểm chứng đáp ứng đảo chiều theo `TC03`–`TC05` (Bảng 4.2, Bảng 4.3).
- **`MT3` — Đo tốc độ Encoder qua ngắt ngoài và lọc số EMA cho biến trở:** **Hoàn thành giải thuật số nguyên trong firmware.** Hàm `motor_rpm_sample()` thực hiện đọc nguyên tử bộ đếm xung từ ngắt cạnh lên `INT0` (`PD2`) kết hợp đọc mức logic kênh B (`PD3`) trong cửa sổ 200 ms, đạt độ phân giải lý thuyết xấp xỉ 0,91 RPM với `ENCODER_PPR = 330`. Hàm `pot_read_pct()` áp dụng bộ lọc trung bình trượt hàm mũ (EMA) bằng dịch bit (`POT_SMOOTH_SHIFT = 2`, $\alpha = 1/4$) kèm vùng chết 2%. *Phần còn chờ:* hiệu chỉnh `ENCODER_PPR` và `ENCODER_INVERT_DIR` theo động cơ thực tế, đo đối chiếu tốc độ chuẩn theo `TC06` và Bảng 4.3–4.4.
- **`MT4` — Giám sát đa kênh LCD 16×2 I2C, UART CLI và bảo vệ lỗi phần cứng `~FAULT`:** **Hoàn thành thiết kế trình điều khiển mức thanh ghi và máy trạng thái bảo vệ.** Mô-đun `lcd_i2c.cpp` giao tiếp PCF8574T (`0x20`) qua TWI 100 kHz có giới hạn vòng chờ `TWI_TIMEOUT_LOOPS = 2000` và bộ đệm chống nhấp nháy; mô-đun `uart_cli.cpp` vận hành ở tốc độ danh định 9600 bps (sai số lý thuyết `+0,16%`) với tập lệnh đầy đủ và telemetry 500 ms; chân `~FAULT` (`PD4`) kích hoạt ngắt động cơ tức thì và chốt lỗi cho đến khi đủ điều kiện phục hồi. *Phần còn chờ:* kiểm thử rút nóng LCD (`TC10`), kích hoạt lỗi thật (`TC09`), chụp ảnh LCD và Serial Terminal (Hình 4.4).
- **`MT5` — Tối ưu firmware, không cảnh báo và xây dựng kịch bản kiểm thử:** **Hoàn thành.** Bản biên dịch PlatformIO/MiniCore đạt trạng thái `SUCCESS` (exit code `0`, `0` cảnh báo), sử dụng **4068 / 7680 B Flash (53,0%)** và **156 / 1024 B SRAM (15,2%)**, không chứa `String`, `float`, `double` hay `<Wire.h>`. Bộ 11 kịch bản kiểm thử (`TC01`–`TC11`) và khung bảng đo (Bảng 4.3, Bảng 4.4) đã sẵn sàng phục vụ nghiệm thu thực nghiệm.

---

## 5.2 Hướng phát triển

Dựa trên các hạn chế đã phân tích ở Mục 4.4.4 và dư địa bộ nhớ còn trống (3612 B Flash, 868 B SRAM), năm hướng nâng cấp có tính khả thi cao cho các phiên bản tiếp theo gồm:

1. **Triển khai bộ điều khiển vòng kín PID số nguyên:** Tận dụng tốc độ phản hồi Encoder sẵn có để xây dựng bộ điều khiển PI hoặc PID sử dụng số học dấu phẩy tĩnh (fixed-point), cho phép động cơ duy trì tốc độ đặt ổn định khi tải thay đổi hoặc điện áp nguồn sụt nhẹ.
2. **Nâng cấp giải mã Encoder 4× quadrature:** Cấu hình thêm ngắt ngoài `INT1` (`PD3`) cùng chế độ phát hiện cả hai cạnh xung trên kênh A và B nhằm tăng độ phân giải đo lên bốn lần, giảm sai số lượng tử ở dải tốc độ thấp và cải thiện độ mượt của vòng lặp PID.
3. **Thay thế tầng nguồn tuyến tính `LM7805` bằng nguồn xung hạ áp (buck):** Sử dụng IC ổn áp xung DC-DC để giảm tổn hao nhiệt $(V_{in} - 5) \cdot I_{\text{load}}$ khi cấp nguồn động cơ điện áp cao, đồng thời thu nhỏ diện tích tản nhiệt trên PCB.
4. **Bổ sung giám sát dòng tải định lượng và giao diện máy tính:** Tích hợp cảm biến dòng (hoặc điện trở shunt khuếch đại nối vào kênh ADC trống của ATmega8L-8P) để hiển thị dòng tiêu thụ và cảnh báo quá tải sớm; phát triển ứng dụng đồ họa trên máy tính (PC) giao tiếp qua UART để đặt tốc độ, vẽ đồ thị đáp ứng thời gian thực và lưu trữ tham số `ENCODER_PPR` vào bộ nhớ EEPROM nội 512 B.
5. **Hoàn thiện kiểm chứng thực nghiệm, EMC và an toàn:** Thực hiện đầy đủ phép đo theo Bảng 4.2–4.4, rà soát báo cáo DRC/ERC KiCad, đánh giá nhiễu điện từ (EMC) từ chuyển mạch cầu H 31,25 kHz lên đường tín hiệu ADC/I2C và đo nhiệt độ làm việc dài hạn trong vỏ hộp kín.

---

# TÀI LIỆU THAM KHẢO

[1] Atmel Corporation (Microchip Technology Inc.), "ATmega8/ATmega8L 8-bit AVR Microcontroller with 8K Bytes In-System Programmable Flash," Datasheet Rev. 2486AA, Feb. 2013. [Online]. Available: https://www.microchip.com/en-us/product/ATMEGA8 *(cần xác minh: URL tải trực tiếp file PDF Rev. 2486AA trên Microchip)*

[2] Texas Instruments, "DRV8872 3.6-A Brushed DC Motor Driver with Fault Reporting (PWM Control)," Datasheet SLVSCZ0C, Jul. 2016. [Online]. Available: https://www.ti.com/lit/ds/symlink/drv8872.pdf. [Accessed: Dec. 24, 2026].

[3] NXP Semiconductors, "PCF8574; PCF8574A Remote 8-bit I/O expander for I2C-bus with interrupt," Product data sheet Rev. 5, May 27, 2013. [Online]. Available: https://www.nxp.com/docs/en/data-sheet/PCF8574_PCF8574A.pdf. [Accessed: Dec. 24, 2026].

[4] Texas Instruments, "PCF8574 Remote 8-Bit I/O Expander for I2C Bus," Datasheet SCPS068. [Online]. Available: https://www.ti.com/lit/ds/symlink/pcf8574.pdf. [Accessed: Dec. 24, 2026].

[5] Texas Instruments, "LM340, LM340A and LM7805 Family Wide VIN 1.5-A Fixed Voltage Regulators," Datasheet SNOSBT0L, Sep. 2016. [Online]. Available: https://www.ti.com/lit/ds/symlink/lm340.pdf. [Accessed: Dec. 24, 2026].

[6] onsemi, "MC7800/MC7800A/NCV7800 Series 1.0 A Positive Voltage Regulators," Datasheet MC7800/D, Rev. 29 *(cần xác minh: URL PDF trực tiếp và ngày phát hành chính xác của bản Rev. 29)*.

[7] Hitachi, Ltd., "HD44780U (LCD-II) Dot Matrix Liquid Crystal Display Controller/Driver," Doc. No. ADE-207-272(Z), Rev. 0.0, Sep. 1999 *(cần xác minh: URL gốc chính thức từ Hitachi/Renesas)*.

[8] Winstar Display Co., Ltd., "WH1602A Character LCD Module Specifications (16×2, ST7066U Controller)," Product Specification *(cần xác minh: số hiệu tài liệu/URL PDF chính thức và đối chiếu riêng với mã WC1602A)*.

[9] Vishay General Semiconductor, "SS32 thru SS36 Surface-Mount Schottky Barrier Rectifier," Doc. No. 88751. [Online]. Available: https://www.vishay.com/docs/88751/ss32.pdf. [Accessed: Dec. 24, 2026].

[10] Panjit International Inc., "SX34 / SX34-AU Low VF Schottky Barrier Rectifier (SMA/DO-214AC, 40 V, 3 A)," *(tham chiếu đối chứng gói SMA — cần xác minh đúng hãng sản xuất SS34 thực tế lắp trên mạch)*.

[11] *"SS8050 NPN Epitaxial Silicon Transistor (SOT-23, 25 V, 1.5 A, marking Y1),"* *(cần xác minh: tên nhà sản xuất, số hiệu datasheet và URL PDF chính thức của biến thể SOT-23 lắp trên mạch)*.

[12] NXP Semiconductors, "I2C-bus specification and user manual," User manual UM10204, Rev. 7.0, Oct. 1, 2021. [Online]. Available: https://www.nxp.com/docs/en/user-guide/UM10204.pdf. [Accessed: Dec. 24, 2026].

---

# PHỤ LỤC

## Phụ lục A: Danh mục linh kiện (BOM) đầy đủ

Bảng A.1 tổng hợp toàn bộ **44 linh kiện lắp trên bo mạch PCB** (khớp chính xác 44 dấu chân linh kiện trong `hardware/hardware.kicad_pcb`), trích xuất trực tiếp từ `hardware/hardware.kicad_sch`. Các linh kiện có thuộc tính không lắp (`dnp = yes`, `in_bom = no`, `on_board = no`) được giải thích riêng bên dưới bảng để đối soát đầy đủ chuỗi ký hiệu `C1`–`C12` trong sơ đồ nguyên lý.

*Bảng A.1: Danh mục linh kiện (BOM) đầy đủ trên bo mạch PCB (44 linh kiện)*

| STT | Ký hiệu trên mạch | Tên / Giá trị linh kiện | Kiểu đóng gói (Footprint KiCad) | Số lượng | Ghi chú kỹ thuật |
| :---: | :--- | :--- | :--- | :---: | :--- |
| 1 | `C1, C2` | Tụ gốm 22 pF | `C_0603_1608Metric_Pad1.08x0.95mm_HandSolder` | 2 | Tụ tải thạch anh `Y1` `[cần xác minh điện áp định mức]` |
| 2 | `C3, C4, C6, C8, C10, C11` | Tụ gốm 100 nF | `C_0603_1608Metric_Pad1.08x0.95mm_HandSolder` | 6 | Tụ lọc nguồn/tách nhiễu `[cần xác minh phân bổ từng IC]` |
| 3 | `C9` | Tụ gốm < 10 nF | `C_0603_1608Metric_Pad1.08x0.95mm_HandSolder` | 1 | Giá trị gốc schematic ghi `<10nf` `[cần xác minh giá trị chính xác]` |
| 4 | `C12` | Tụ hóa phân cực 100 µF | `CP_Elec_6.3x5.9` | 1 | Tụ lọc nguồn lớn `[cần xác minh điện áp định mức ≥ V_in]` |
| 5 | `D1, D2, D3, D4` | LED chỉ thị SMD | `LED_0603_1608Metric_Pad1.05x0.95mm_HandSolder` | 4 | `[cần xác minh màu LED và tín hiệu nối từng chân]` |
| 6 | `D5` | Diode Schottky `SS34` (40 V, 3 A) | `Diode_SMD:D_SMA` | 1 | Chống ngược cực nguồn vào `[cần xác minh hãng sản xuất gói SMA]` [9], [10] |
| 7 | `DS1` | Màn hình LCD 16×2 `WC1602A` | `Display:WC1602A` | 1 | Tương thích tập lệnh HD44780U [7], [8] |
| 8 | `J1` | Domino bắt vít 6 chân (`Motor`) | `TerminalBlock_Phoenix_MKDS-1,5-6-5.08_1x06_P5.08mm_Horizontal` | 1 | Đầu nối động cơ DC (`M1`, `M2`) và kênh Encoder |
| 9 | `J3` | Rào cắm 1×3 (`Uart`) | `PinHeader_1x03_P2.54mm_Vertical` | 1 | Giao tiếp UART (`RX`, `TX`, `GND`) 9600 bps |
| 10 | `J4` | Domino bắt vít 2 chân (`Power`) | `TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal` | 1 | Ngõ vào nguồn DC chính |
| 11 | `J5` | Rào cắm kép 2×3 (`Debug_ISP`) | `PinHeader_2x03_P2.54mm_Vertical` | 1 | Cổng nạp chương trình ISP chuẩn 6 chân |
| 12 | `JP1, JP2` | Cầu hàn 2 chân mở | `SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm` | 2 | `[cần xác minh chức năng kết nối mặc định trên mạch]` |
| 13 | `NRST_SW1, Run_Backward1, Run_Forward1, Stop1` | Nút nhấn 6 mm cắm lỗ | `Button_Switch_THT:SW_PUSH_6mm` | 4 | Nút reset `NRST` và 3 nút điều khiển `BACK`, `FWD`, `STOP` |
| 14 | `Q1` | Transistor NPN `SS8050` (25 V, 1,5 A) | `Package_TO_SOT_SMD:SOT-23` | 1 | Khóa đóng cắt đèn nền LCD `[cần xác minh hãng sản xuất]` [11] |
| 15 | `R1` | Điện trở 100 Ω | `R_0603_1608Metric_Pad0.98x0.95mm_HandSolder` | 1 | `Net-(JP1-A)` ↔ `A` (hạn dòng đèn nền LCD `DS1.15`) |
| 16 | `R2, R3, R5` | Điện trở 4,7 kΩ (SMD) | `R_0603_1608Metric_Pad0.98x0.95mm_HandSolder` | 3 | `R3`, `R5` kéo lên bus I2C [12]; `R2`: `P3` ↔ `+5V` (kéo lên cực B `Q1 SS8050`) |
| 17 | `R4, R6` | Điện trở 10 kΩ (SMD) | `R_0603_1608Metric_Pad0.98x0.95mm_HandSolder` | 2 | `R4`: `NRST` ↔ `+5V` (kéo lên chân Reset `U1.1`); `R6`: `PD4` ↔ `+5V` (kéo lên `~FAULT` của `U4.4` / `U1.6`) |
| 18 | `R7, R8` | Điện trở 4,7 kΩ (cắm dọc) | `R_Axial_DIN0204_L3.6mm_D1.6mm_P2.54mm_Vertical` | 2 | Kéo lên ngoài hai kênh tín hiệu Encoder |
| 19 | `RN1` | Mạng điện trở 4×1 kΩ | `Resistor_SMD:R_Array_Convex_4x0603` | 1 | Mạng kéo xuống cụm nút nhấn / hạn dòng LED `[cần xác minh]` |
| 20 | `RN2` | Mạng điện trở 4×4,7 kΩ | `Resistor_SMD:R_Array_Convex_4x0603` | 1 | `[cần xác minh net từng nhánh điện trở]` |
| 21 | `RV1, RV2` | Biến trở tinh chỉnh 10 kΩ | `Potentiometer_THT:Potentiometer_Bourns_3296W_Vertical` | 2 | `RV1`: `GND`/`ADC0`/`+5V` (chiết áp chỉnh tốc độ); `RV2`: `GND`/`VO`/`+5V` (chiết áp chỉnh tương phản LCD) |
| 22 | `U1` | Vi điều khiển `ATmega8L-8P` | `Package_DIP:DIP-28_W7.62mm` | 1 | 8 MHz, 8 KB Flash, 1 KB SRAM, 512 B EEPROM [1] |
| 23 | `U2` | IC ổn áp tuyến tính `LM7805` | `Package_TO_SOT_THT:TO-220-3_Horizontal_TabDown` | 1 | Ổn áp +5 V (biên an toàn 1,0 A nếu chưa chốt hãng) [5], [6] |
| 24 | `U3` | IC mở rộng I/O `PCF8574T` | `Package_SO:SOIC-16W_7.5x10.3mm_P1.27mm` | 1 | Giao tiếp I2C 7-bit địa chỉ `0x20` (`A0=A1=A2=GND`) [3], [4] |
| 25 | `U4` | IC lái cầu H `DRV8872DDA` | `Package_SO:Texas_HTSOP-8-1EP_3.9x4.9mm_P1.27mm_EP2.95x4.9mm_Mask2.4x3.1mm_ThermalVias` | 1 | Cầu H đơn, báo lỗi `~FAULT`, có pad tản nhiệt PowerPAD [2] |
| 26 | `Y1` | Thạch anh dao động 8 MHz | `Crystal:Crystal_HC49-4H_Vertical` | 1 | Cung cấp xung nhịp ngoài cho `ATmega8L-8P` `[cần xác minh sai số ppm]` |
| **Tổng** | **44 ký hiệu** | **Tổng linh kiện lắp trên PCB** | **Khớp 44 footprints trong `hardware.kicad_pcb`** | **44** | **Kiểm tra cộng tổng: 2+6+1+1+4+1+1+1+1+1+1+2+4+1+1+3+2+2+1+1+2+1+1+1+1+1 = 44** |

> **Ghi chú đối soát linh kiện không lắp (DNP):** Trong tệp sơ đồ nguyên lý `hardware/hardware.kicad_sch` còn hai tụ `C5` (10 µF, `0603`) và `C7` (10 µF, `0603`) được đánh dấu `(dnp yes)`, `(in_bom no)`, `(on_board no)`. Do đó, cả hai tụ này **không** có footprint trên PCB và **không** được cộng vào tổng 44 linh kiện lắp ráp ở Bảng A.1.

---

## Phụ lục B: Ánh xạ thanh ghi ATmega8L-8P và cấu trúc thư mục mã nguồn

Bảng B.1 thống kê toàn bộ các thanh ghi ngoại vi và cổng I/O của vi điều khiển ATmega8L-8P thực tế được truy cập trực tiếp trong firmware (`firmware/src/*.cpp`). Lưu ý rằng `Timer0` do lõi `MiniCore` quản lý để cung cấp hàm `millis()`, và ngắt ngoài `INT1` (`PD3`) hiện chưa được kích hoạt trong thanh ghi `GICR`.

*Bảng B.1: Ánh xạ các thanh ghi ATmega8L-8P sử dụng trực tiếp trong firmware*

| Khối ngoại vi | Thanh ghi | Bit / Giá trị cấu hình chính | Chức năng trong hệ thống | Tệp nguồn sử dụng |
| :--- | :--- | :--- | :--- | :--- |
| **Timer1 (PWM 8-bit)** | `TCCR1A` | `WGM10`, bật `COM1A1` (thuận) hoặc `COM1B1` (ngược); tắt cả hai khi dừng | Chọn Fast PWM 8-bit, đóng/ngắt kênh `OC1A`/`OC1B` | `motor_control.cpp` |
| **Timer1 (PWM 8-bit)** | `TCCR1B` | `WGM12`, `CS10` (prescaler `clk/1`) | Thiết lập tần số PWM 31,25 kHz tại 8 MHz | `motor_control.cpp` |
| **Timer1 (PWM 8-bit)** | `OCR1A`, `OCR1B` | `0..255` (`duty * 255 / 100`) | Định chu kỳ nhiệm vụ cho `IN1` (`PB1`) và `IN2` (`PB2`) | `motor_control.cpp` |
| **Ngắt ngoài (`INT0`)** | `MCUCR` | `ISC01 = 1`, `ISC00 = 1` | Kích hoạt ngắt `INT0` ở cạnh lên xung kênh A Encoder | `motor_control.cpp` |
| **Ngắt ngoài (`INT0`)** | `GICR` | `INT0 = 1` | Cho phép ngắt ngoài `INT0` (`PD2`) | `motor_control.cpp` |
| **Trạng thái CPU** | `SREG` | Lưu `SREG`, gọi `cli()`, khôi phục `SREG` | Đọc và xóa nguyên tử bộ đếm `enc_ticks` | `motor_control.cpp` |
| **ADC 10-bit** | `ADMUX` | `REFS0 = 1`, `POT_ADC_CH = 0` (`PC0`) | Chọn điện áp tham chiếu `AVcc`, kênh `ADC0` | `motor_control.cpp` |
| **ADC 10-bit** | `ADCSRA`, `ADC` | `ADEN`, `ADPS2:0 = 111` (`clk/128`), `ADSC` | Chuyển đổi ADC tốc độ 62,5 kHz đọc biến trở `RV1` | `motor_control.cpp` |
| **USART (UART)** | `UBRRH`, `UBRRL` | `UBRRH = 0`, `UBRRL = 51` | Thiết lập tốc độ 9600 bps ở 8 MHz (`U2X = 0`) | `uart_cli.cpp` |
| **USART (UART)** | `UCSRA` | Kiểm tra cờ `RXC` và `UDRE` | Nhận không chặn theo vòng hỏi và chờ bộ đệm phát rỗng | `uart_cli.cpp` |
| **USART (UART)** | `UCSRB` | `RXEN`, `TXEN` | Cho phép bộ thu và bộ phát nối tiếp | `uart_cli.cpp` |
| **USART (UART)** | `UCSRC` | `URSEL`, `UCSZ1`, `UCSZ0` | Chọn khung truyền bất đồng bộ 8 bit dữ liệu, 1 stop, không parity (8N1) | `uart_cli.cpp` |
| **USART (UART)** | `UDR` | Byte dữ liệu 8-bit | Đọc/ghi dữ liệu UART | `uart_cli.cpp` |
| **TWI — I2C Controller (Master)** | `TWBR`, `TWSR` | `TWBR = 32`, `TWSR = 0` (`TWPS = 0`) | Thiết lập tốc độ xung nhịp `SCL` bằng 100 kHz ở 8 MHz [1], [12] | `lcd_i2c.cpp` |
| **TWI — I2C Controller (Master)** | `TWCR` | `TWEN`, `TWINT`, `TWSTA`, `TWSTO` | Điều khiển `START`, truyền byte, `STOP` kèm thoát chờ 2000 vòng | `lcd_i2c.cpp` |
| **TWI — I2C Controller (Master)** | `TWDR` | `(LCD_I2C_ADDR << 1)` và byte dữ liệu | Truyền địa chỉ `PCF8574T` (`0x20` ghi `0x40`) và nibble LCD | `lcd_i2c.cpp` |
| **Cổng I/O số** | `DDRB`, `PORTB` | `PB1` (`MOTOR_IN1_PIN`), `PB2` (`MOTOR_IN2_PIN`) | Ngõ ra điều khiển IC cầu H, kéo mức thấp khi coast | `motor_control.cpp` |
| **Cổng I/O số** | `DDRC`, `PORTC` | `PC0` (`POT_ADC_CH`) | Ngõ vào analog không kéo lên nội | `motor_control.cpp` |
| **Cổng I/O số** | `DDRD`, `PORTD`, `PIND` | `PD2`–`PD4` (Encoder/`~FAULT`); `PD5`–`PD7` (3 nút nhấn) | Đọc Encoder, phát hiện `~FAULT` mức thấp và quét nút nhấn mức cao | `motor_control.cpp`, `buttons.cpp` |

Cấu trúc thư mục chính của phần cứng (`hardware/`) và phần mềm (`firmware/`) trong kho mã nguồn dự án được tổ chức như sau:

```text
HuyThuan/
├── hardware/
│   ├── hardware.kicad_sch              # Sơ đồ nguyên lý KiCad 9.0
│   ├── hardware.kicad_pcb              # Mạch in 2 lớp (85,00 x 85,68 mm, 44 footprints)
│   └── HuyThuan_Gerber/
│       └── HuyThuan.zip                # Gói xuất sản xuất Gerber
└── firmware/
    ├── platformio.ini                  # Cấu hình PlatformIO, MiniCore, ATmega8 @ 8 MHz, COM15
    ├── include/
    │   ├── config.h                    # Hằng số thời gian, chân MCU, enum/struct trạng thái
    │   ├── motor_control.h             # Khai báo PWM, ngắt Encoder, ~FAULT, ADC/EMA
    │   ├── buttons.h                   # Khai báo chống dội và nhận diện nhấn ngắn/giữ
    │   ├── lcd_i2c.h                   # Khai báo trình điều khiển LCD 16x2 qua TWI
    │   └── uart_cli.h                  # Khai báo giao diện dòng lệnh và telemetry UART
    └── src/
        ├── main.cpp                    # setup(), loop() không chặn, máy trạng thái & ramp
        ├── motor_control.cpp           # Cài đặt Timer1 PWM, INT0, ADC0, lọc EMA
        ├── buttons.cpp                 # Cài đặt debounce 30 ms, giữ STOP >= 1500 ms
        ├── lcd_i2c.cpp                 # Cài đặt TWI 100 kHz có timeout & cache khung LCD
        └── uart_cli.cpp                # Cài đặt USART 9600 bps 8N1 & bộ phân tích lệnh CLI
```
