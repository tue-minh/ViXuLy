# CHƯƠNG 5: KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

## 5.1 Kết luận

Đề tài đã hoàn thành thiết kế phần cứng, xây dựng firmware tối ưu cho ATmega8L-8P và kiểm tra tĩnh mã nguồn. Việc hàn lắp, đo dạng sóng và thử tải thực tế còn chờ thực hiện theo kịch bản ở Chương 4. Đối chiếu với năm mục tiêu `MT1`–`MT5`, kết quả như sau:

- **`MT1` — Thiết kế mạch nguyên lý và mạch in PCB 2 lớp trên KiCad:** **Hoàn thành ở mức thiết kế và xuất tệp sản xuất.** Bộ thiết kế gồm sơ đồ nguyên lý `hardware/hardware.kicad_sch`, mạch in hai lớp `hardware/hardware.kicad_pcb` và gói Gerber `hardware/HuyThuan_Gerber/HuyThuan.zip`. Bo mạch rộng 85,00 mm × 85,68 mm, có 44 dấu chân linh kiện, 415 đoạn mạch (0,4 / 1,0 / 2,0 mm) và 64 lỗ xuyên. *Phần còn chờ:* báo cáo ERC/DRC chính thức, hàn lắp bo mạch, xác minh hãng của `SS34` và `SS8050`, và ảnh bo mạch thực (Hình 4.2).
- **`MT2` — Điều khiển động cơ DC bằng PWM 31,25 kHz, đảo chiều, tăng/giảm tốc mượt và hai chế độ hoạt động:** **Hoàn thành phần logic firmware.** `Timer1` chạy Fast PWM 8-bit trên `OC1A`/`OC1B` với tần số danh định 31,25 kHz. Động cơ thả trôi khi chu kỳ nhiệm vụ bằng 0%. Bộ tăng giảm tốc ±2% mỗi 50 ms đưa ngõ ra từ 0% lên 100% trong 2,5 s. Việc chuyển giữa `MODE_POT` và `MODE_BTN` giữ nguyên giá trị ngõ ra (bumpless transfer). *Phần còn chờ:* đo dạng sóng PWM bằng dao động ký trên Hình 4.3 và kiểm chứng đáp ứng theo `TC03`–`TC05` trong Bảng 4.2 và Bảng C.1.
- **`MT3` — Đo tốc độ Encoder qua ngắt ngoài và lọc số EMA cho biến trở:** **Hoàn thành giải thuật số nguyên trong firmware.** Hàm `motor_rpm_sample()` đọc nguyên tử bộ đếm xung của ngắt cạnh lên `INT0` trên `PD2` và lấy chiều quay từ mức kênh B trên `PD3` trong cửa sổ 200 ms. Với `ENCODER_PPR = 330`, độ phân giải lý thuyết xấp xỉ 0,91 RPM. Hàm `pot_read_pct()` lọc EMA bằng dịch bit (`POT_SMOOTH_SHIFT = 2`, $\alpha = 1/4$) và áp vùng chết 2%. *Phần còn chờ:* hiệu chỉnh `ENCODER_PPR`, `ENCODER_INVERT_DIR` theo động cơ thực và đối chiếu tốc kế theo `TC06`, Bảng C.1, Bảng C.2.
- **`MT4` — Giám sát đa kênh LCD 16×2 I2C, UART CLI và bảo vệ lỗi phần cứng `~FAULT`:** **Hoàn thành thiết kế trình điều khiển mức thanh ghi và logic chốt lỗi.** Mô-đun `lcd_i2c.cpp` giao tiếp `PCF8574T` (`0x20`) qua TWI 100 kHz, có giới hạn `TWI_TIMEOUT_LOOPS = 2000` và bộ đệm chống nhấp nháy. Mô-đun `uart_cli.cpp` chạy 9600 bps (lệch lý thuyết +0,16%) với tám lệnh và telemetry 500 ms. Khi vòng `loop()` thấy `PD4` ở mức thấp, firmware cắt PWM và chốt lỗi đến khi đủ điều kiện phục hồi. Do `PD4` được thăm dò, xung `OCP` ngắn cỡ 3 ms có thể bị bỏ sót (mục 4.4.4). *Phần còn chờ:* kiểm thử rút LCD ở `TC10`, kích hoạt lỗi thật ở `TC09` và ảnh LCD cùng Serial Terminal trên Hình 4.4.
- **`MT5` — Tối ưu firmware, không cảnh báo và xây dựng kịch bản kiểm thử:** **Hoàn thành.** Bản biên dịch PlatformIO/MiniCore đạt `SUCCESS` với exit code `0` và 0 cảnh báo. Firmware dùng **4068 / 7680 B Flash, tức 53,0%**, và **156 / 1024 B SRAM, tức 15,2%**. Mã nguồn không chứa `String`, `float`, `double` hay `<Wire.h>`. Bộ 11 ca `TC01`–`TC11` trong Bảng 4.2 và hai phiếu ghi số liệu Bảng C.1, Bảng C.2 đã sẵn sàng cho nghiệm thu thực nghiệm.

---

## 5.2 Hướng phát triển

Từ các hạn chế ở mục 4.4.4 và dư địa bộ nhớ còn trống (3612 B Flash, 868 B SRAM), sáu hướng nâng cấp khả thi cho phiên bản sau gồm:

1. **Triển khai bộ điều khiển vòng kín PID số nguyên:** Dùng tốc độ phản hồi Encoder sẵn có để xây dựng bộ PI hoặc PID số học dấu phẩy tĩnh. Động cơ nhờ đó giữ tốc độ đặt ổn định khi tải đổi hoặc nguồn sụt nhẹ.
2. **Nâng cấp giải mã Encoder 4× quadrature:** Bật thêm ngắt `INT1` (`PD3`) và bắt cả hai cạnh của kênh A và B. Độ phân giải tăng bốn lần (Bảng 2.3), sai số lượng tử ở tốc độ thấp giảm và vòng PID chạy mượt hơn.
3. **Bắt xung `OCP` ngắn và giảm thời gian chặn của vòng lặp:** Nâng cấp việc phát hiện `~FAULT` từ thăm dò sang ngắt ngoài, việc này cần đưa `nFAULT` sang chân có ngắt ngoài ở phiên bản PCB sau vì `PD4` không có ngắt ngoài. Ngoài ra, dùng bộ đệm vòng phát (ring buffer) để truyền UART không chặn, thay cho việc chờ cờ `UDRE`. Hai thay đổi này giúp bắt được xung `OCP` thoáng qua cỡ 3 ms, như phân tích ở mục 3.4.6.
4. **Thay tầng nguồn tuyến tính `LM7805` bằng nguồn xung hạ áp (buck):** Bộ DC-DC giảm tổn hao nhiệt theo (2.8) khi cấp động cơ ở điện áp cao. Diện tích tản nhiệt trên PCB cũng nhỏ đi.
5. **Bổ sung giám sát dòng tải và giao diện máy tính:** Nối cảm biến dòng hoặc điện trở shunt có khuếch đại vào một kênh ADC còn trống để hiển thị dòng và cảnh báo quá tải sớm. Ứng dụng đồ họa trên máy tính có thể đặt tốc độ, vẽ đồ thị đáp ứng và lưu `ENCODER_PPR` vào EEPROM nội 512 B.
6. **Hoàn thiện kiểm chứng thực nghiệm, EMC và an toàn:** Thực hiện đủ phép đo theo Bảng 4.2, Bảng C.1 và Bảng C.2, rồi rà soát báo cáo ERC/DRC của KiCad. Đánh giá nhiễu từ chuyển mạch cầu H 31,25 kHz lên đường ADC và I2C. Đo thêm nhiệt độ làm việc dài hạn trong vỏ hộp kín.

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

Bảng A.1 liệt kê 44 linh kiện lắp trên PCB, khớp với 44 dấu chân trong `hardware/hardware.kicad_pcb`. Số liệu lấy từ `hardware/hardware.kicad_sch` và được đối chiếu với kết nối mạng trên PCB. Hai tụ không lắp được giải thích ngay dưới bảng để đối soát đủ chuỗi `C1`–`C12`.

*Bảng A.1: Danh mục linh kiện (BOM) đầy đủ trên bo mạch PCB (44 linh kiện)*

| STT | Ký hiệu trên mạch | Tên / Giá trị linh kiện | Kiểu đóng gói (Footprint KiCad) | Số lượng | Ghi chú kỹ thuật |
| :---: | :--- | :--- | :--- | :---: | :--- |
| 1 | `C1, C2` | Tụ gốm 22 pF | `C_0603_1608Metric_Pad1.08x0.95mm_HandSolder` | 2 | Tụ tải thạch anh `Y1` |
| 2 | `C3, C4, C6, C8, C10, C11` | Tụ gốm 100 nF | `C_0603_1608Metric_Pad1.08x0.95mm_HandSolder` | 6 | `C3`, `C4`, `C10`: `+5V` ↔ `GND`. `C11`: `VCC` ↔ `GND`. `C6`: `ADC0` ↔ `GND`, lọc RC cho `RV1`. `C8`: `AREF` ↔ `GND` |
| 3 | `C9` | Tụ gốm < 10 nF | `C_0603_1608Metric_Pad1.08x0.95mm_HandSolder` | 1 | Lọc chân `NRST`. Sơ đồ ghi `<10nf` `[cần xác minh: giá trị chính xác của C9]` |
| 4 | `C12` | Tụ hóa phân cực 100 µF | `CP_Elec_6.3x5.9` | 1 | Tụ lọc rail `VCC` `[cần xác minh: điện áp định mức, cần lớn hơn điện áp nguồn tại J4]` |
| 5 | `D1, D2, D3, D4` | LED chỉ thị SMD | `LED_0603_1608Metric_Pad1.05x0.95mm_HandSolder` | 4 | `D1`: báo nguồn `+5V`, hạn dòng qua `RN1`. `D2`, `D3`, `D4`: báo nút `Run_Backward` (`PD5`), `Stop` (`PD6`), `Run_Forward` (`PD7`), hạn dòng qua `RN2`. `[cần xác minh: màu LED]` |
| 6 | `D5` | Diode Schottky `SS34` (40 V, 3 A) | `Diode_SMD:D_SMA` | 1 | Chống ngược cực nguồn vào; hãng sản xuất xem mục 2.5 [9], [10] |
| 7 | `DS1` | Màn hình LCD 16×2 `WC1602A` | `Display:WC1602A` | 1 | Tương thích tập lệnh `HD44780U` [7], [8] |
| 8 | `J1` | Domino bắt vít 6 chân (`Motor`) | `TerminalBlock_Phoenix_MKDS-1,5-6-5.08_1x06_P5.08mm_Horizontal` | 1 | `1:M1, 2:M2, 3:GND, 4:INT0, 5:INT1, 6:+5V` |
| 9 | `J3` | Rào cắm 1×3 (`Uart`) | `PinHeader_1x03_P2.54mm_Vertical` | 1 | `1:GND, 2:TX_MCU, 3:RX_MCU`; 9600 bps |
| 10 | `J4` | Domino bắt vít 2 chân (`Power`) | `TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal` | 1 | Ngõ vào nguồn DC chính |
| 11 | `J5` | Rào cắm kép 2×3 (`Debug_ISP`) | `PinHeader_2x03_P2.54mm_Vertical` | 1 | Thứ tự chân tùy chỉnh `1:GND, 2:NRST, 3:MOSI, 4:SCK, 5:+5V qua JP2, 6:MISO`, khác chuẩn AVR ISP 6 chân (mục 3.2.2) |
| 12 | `JP1, JP2` | Cầu hàn 2 chân, mở mặc định | `SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm` | 2 | `JP1`: `+5V` ↔ `R1` → `DS1.15`, phải hàn chập để bật đèn nền LCD. `JP2`: `+5V` ↔ chân 5 của `J5`, chỉ hàn khi cấp nguồn từ bộ nạp |
| 13 | `NRST_SW, Run_Backward, Run_Forward, Stop` | Nút nhấn 6 mm cắm lỗ | `Button_Switch_THT:SW_PUSH_6mm` | 4 | `NRST_SW` đặt lại vi điều khiển; ba nút còn lại là `Run_Backward`, `Run_Forward`, `Stop` |
| 14 | `Q1` | Transistor NPN `SS8050` (25 V, 1,5 A) | `Package_TO_SOT_SMD:SOT-23` | 1 | Khóa phía thấp cho đèn nền LCD, nền nối `P3` của `U3`; hãng sản xuất xem mục 2.5 [11] |
| 15 | `R1` | Điện trở 100 Ω | `R_0603_1608Metric_Pad0.98x0.95mm_HandSolder` | 1 | Hạn dòng đèn nền LCD, nối `JP1` với `DS1.15` |
| 16 | `R2, R3, R5` | Điện trở 4,7 kΩ (SMD) | `R_0603_1608Metric_Pad0.98x0.95mm_HandSolder` | 3 | `R3` kéo lên `SCL` (`PC5`), `R5` kéo lên `SDA` (`PC4`) [12]; `R2` kéo `P3` của `U3` lên `+5V`, cấp dòng nền cho `Q1` |
| 17 | `R4, R6` | Điện trở 10 kΩ (SMD) | `R_0603_1608Metric_Pad0.98x0.95mm_HandSolder` | 2 | `R4` kéo `NRST` (`PC6`) lên `+5V`; `R6` kéo `~FAULT` (`PD4`) lên `+5V` |
| 18 | `R7, R8` | Điện trở 4,7 kΩ (cắm dọc) | `R_Axial_DIN0204_L3.6mm_D1.6mm_P2.54mm_Vertical` | 2 | `R8` kéo `INT0` (`PD2`, kênh A) lên `+5V`; `R7` kéo `INT1` (`PD3`, kênh B) lên `+5V` |
| 19 | `RN1` | Mạng điện trở 4×1 kΩ | `Resistor_SMD:R_Array_Convex_4x0603` | 1 | Một nhánh hạn dòng `D1`; ba nhánh kéo xuống `GND` cho `PD7`, `PD6`, `PD5` |
| 20 | `RN2` | Mạng điện trở 4×4,7 kΩ | `Resistor_SMD:R_Array_Convex_4x0603` | 1 | Ba nhánh hạn dòng `D4`, `D3`, `D2` xuống `GND`; nhánh chân 4–5 bỏ trống |
| 21 | `RV1, RV2` | Biến trở tinh chỉnh 10 kΩ | `Potentiometer_THT:Potentiometer_Bourns_3296W_Vertical` | 2 | `RV1`: `GND`/`ADC0`/`+5V`, chỉnh tốc độ. `RV2`: `GND`/`VO`/`+5V`, chỉnh tương phản LCD |
| 22 | `U1` | Vi điều khiển `ATmega8L-8P` | `Package_DIP:DIP-28_W7.62mm` | 1 | 8 MHz, 8 KB Flash, 1 KB SRAM, 512 B EEPROM [1] |
| 23 | `U2` | IC ổn áp tuyến tính `LM7805` | `Package_TO_SOT_THT:TO-220-3_Horizontal_TabDown` | 1 | Ổn áp +5 V; giữ dòng tải dưới 1,0 A (mục 2.5) [5], [6] |
| 24 | `U3` | IC mở rộng I/O `PCF8574T` | `Package_SO:SOIC-16W_7.5x10.3mm_P1.27mm` | 1 | I2C địa chỉ 7-bit `0x20` (`A0=A1=A2=GND`) [3], [4] |
| 25 | `U4` | IC lái cầu H `DRV8872DDA` | `Package_SO:Texas_HTSOP-8-1EP_3.9x4.9mm_P1.27mm_EP2.95x4.9mm_Mask2.4x3.1mm_ThermalVias` | 1 | Cầu H đơn, báo lỗi `~FAULT`, có PowerPAD tản nhiệt [2] |
| 26 | `Y1` | Thạch anh dao động 8 MHz | `Crystal:Crystal_HC49-4H_Vertical` | 1 | Xung nhịp ngoài cho `ATmega8L-8P`; dung sai ppm xem mục 4.4.2 |
| **Tổng** | **44 ký hiệu** | **Tổng linh kiện lắp trên PCB** | **Khớp 44 dấu chân trong `hardware.kicad_pcb`** | **44** | **Cộng tổng: 2+6+1+1+4+1+1+1+1+1+1+2+4+1+1+3+2+2+1+1+2+1+1+1+1+1 = 44** |

> **Ghi chú linh kiện không lắp (DNP):** Sơ đồ nguyên lý còn hai tụ `C5` và `C7` (10 µF, `0603`) mang thuộc tính `dnp`, `in_bom no`, `on_board no`. Hai tụ này không có dấu chân trên PCB nên không nằm trong tổng 44 linh kiện của Bảng A.1.

---

## Phụ lục B: Ánh xạ thanh ghi ATmega8L-8P và cấu trúc thư mục mã nguồn

Bảng B.1 liệt kê các thanh ghi ngoại vi và cổng I/O mà firmware (`firmware/src/*.cpp`) truy cập trực tiếp. `Timer0` do lõi `MiniCore` quản lý để cấp hàm `millis()`. Ngắt ngoài `INT1` (`PD3`) chưa được bật trong thanh ghi `GICR`.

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

Cấu trúc thư mục chính của phần cứng `hardware/` và phần mềm `firmware/` trong kho mã nguồn như sau:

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
        ├── motor_control.cpp           # Cài đặt Timer1 PWM, INT0, ADC0, lọc EMA, POT_DEADBAND_PCT
        ├── buttons.cpp                 # Cài đặt debounce 30 ms, giữ Stop >= 1500 ms
        ├── lcd_i2c.cpp                 # Cài đặt TWI 100 kHz có timeout & cache khung LCD
        └── uart_cli.cpp                # Cài đặt USART 9600 bps 8N1 & bộ phân tích lệnh CLI
```

---

## Phụ lục C: Phiếu ghi số liệu đo kiểm thực nghiệm

Phụ lục này gồm hai phiếu ghi cho kế hoạch đo ở mục 4.3. Bảng C.1 ghi đặc tính PWM và tốc độ theo chu kỳ nhiệm vụ đặt; giá trị `OCR` đã tính sẵn theo (3.3). Bảng C.2 ghi dòng tải, nhiệt độ IC và sai số tốc độ $\delta$ tính theo (4.1). Mọi ô đánh dấu `…` đang chờ số liệu đo `[cần số liệu: toàn bộ giá trị đo của Bảng C.1 và Bảng C.2, kèm mô-men hoặc điện trở của tải định mức]`.

*Bảng C.1: Phiếu ghi kết quả đo đặc tính PWM và tốc độ động cơ theo chu kỳ nhiệm vụ đặt*

| Chế độ / Chiều | `duty_pct` đặt (%) | `OCR` tính theo (3.3) | Điện áp trung bình động cơ (V) | Tần số PWM đo (kHz) | $\text{RPM}_{\text{đo}}$ (RPM) | $\text{RPM}_{\text{chuẩn}}$ (RPM) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `STP` | 0 | 0 | … | … | … | … |
| `FWD` | 20 | 51 | … | … | … | … |
| `FWD` | 40 | 102 | … | … | … | … |
| `FWD` | 60 | 153 | … | … | … | … |
| `FWD` | 80 | 204 | … | … | … | … |
| `FWD` | 100 | 255 | … | … | … | … |
| `REV` | 20 | 51 | … | … | … | … |
| `REV` | 40 | 102 | … | … | … | … |
| `REV` | 60 | 153 | … | … | … | … |
| `REV` | 80 | 204 | … | … | … | … |
| `REV` | 100 | 255 | … | … | … | … |

*Bảng C.2: Phiếu ghi kết quả kiểm thử dòng tải, nhiệt độ IC và sai số đo tốc độ*

| Điều kiện tải | Mức PWM đặt (%) | Dòng nguồn tổng $I_{\text{load}}$ (A) | Nhiệt độ `LM7805` ($^\circ\text{C}$) | Nhiệt độ `DRV8872DDA` ($^\circ\text{C}$) | Sai số $\delta$ (%) | Ghi chú / Hiện tượng bất thường |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Không tải | 50 | … | … | … | … | … |
| Không tải | 100 | … | … | … | … | … |
| Tải định mức | 50 | … | … | … | … | … |
| Tải định mức | 100 | … | … | … | … | … |
| Quá tải ngắn hạn / kẹt trục | … | … | … | … | … | Kiểm tra kích hoạt `OCP` và `~FAULT` [2] |
