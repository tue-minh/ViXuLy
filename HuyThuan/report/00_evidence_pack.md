# Verified Evidence Pack — Linh kiện cốt lõi đề tài điều khiển động cơ DC bằng ATmega8L-8P

> **Chuẩn trích dẫn:** IEEE (đánh số `[1]`–`[12]`, sẵn sàng chép vào Chương 5).  
> **Quy ước nhãn:** `[Dữ kiện đã xác minh]` · `[Nhận định tác giả khác]` · `[Suy luận]` · `[cần xác minh: ...]` · `[cần số liệu: ...]`.  
> **Ngày tra cứu:** 24/12/2026.

---

## 1. Bảng thông số kỹ thuật đã kiểm chứng theo từng linh kiện

| Linh kiện | Thông số kỹ thuật đã kiểm chứng (kèm đơn vị & điều kiện) | Loại thông tin | Nguồn |
| :--- | :--- | :--- | :--- |
| **ATmega8L-8P** *(Microchip / Atmel)* | Kiến trúc 8-bit AVR RISC (130 lệnh, đa số thực thi 1 chu kỳ xung nhịp); Flash ISP **8 KB**; SRAM **1 KB**; EEPROM **512 B**; **23** chân I/O lập trình được. | `[Dữ kiện đã xác minh]` | `[1]` |
| **ATmega8L-8P** | Biến thể `L`: $V_{CC} = 2,7\text{–}5,5\text{ V}$, tốc độ $0\text{–}8\text{ MHz}$ *(so với ATmega8 chuẩn: $4,5\text{–}5,5\text{ V}$, $0\text{–}16\text{ MHz}$)*. Hậu tố `P` = PDIP-28; hậu tố `U` (`-8PU`) = không chì/RoHS. | `[Dữ kiện đã xác minh]` | `[1]` |
| **ATmega8L-8P** | Ngoại vi trên gói PDIP-28: **6 kênh ADC 10-bit** *(bản TQFP/QFN có 8 kênh)*; 2 Timer/Counter 8-bit; **1 Timer/Counter 16-bit** (prescaler, compare, capture); 3 kênh PWM; **USART** lập trình được; **TWI** (tương thích I2C); SPI; ngắt ngoài **`INT0`** (PD2) và **`INT1`** (PD3); Watchdog Timer; Analog Comparator; 5 chế độ ngủ. | `[Dữ kiện đã xác minh]` | `[1]` |
| **DRV8872DDA** *(Texas Instruments)* | IC lái động cơ DC chổi than cầu H đơn; $V_M = 6,5\text{–}45\text{ V}$; dòng ra cực đại **3,6 A peak**; dòng hiệu dụng liên tục ~**2 A RMS** *(theo tóm tắt phân phối — `[cần xác minh: giá trị dòng liên tục/RMS chính thức trong bảng Recommended Operating Conditions bản PDF đầy đủ SLVSCZ0]`)*; hỗ trợ PWM đến **100 kHz**. | `[Dữ kiện đã xác minh]` / `[cần xác minh]` | `[2]` |
| **DRV8872DDA** | Điều khiển 2 chân `IN1`, `IN2` (có điện trở kéo xuống nội); chân báo lỗi **`nFAULT`** dạng open-drain, tích cực mức thấp (active-LOW). | `[Dữ kiện đã xác minh]` | `[2]` |
| **DRV8872DDA** | Cơ chế bảo vệ tích hợp: **UVLO** ($V_M < V_{UVLO}$ → tắt cầu H, `nFAULT` = LOW, tự phục hồi khi $V_M > V_{UVLO}$); **OCP** ($I_{OUT} > I_{OCP}$ lâu hơn $t_{OCP}$, tự thử lại sau $t_{RETRY} \approx 3\text{ ms}$; tham khảo kỹ thuật TI $I_{OCP} \approx 4,5\text{ A}$ typ.); **TSD** ($T_J \approx 150\,^\circ\text{C}$ typ., tự phục hồi khi $T_J < T_{SD} - T_{HYS}$). `[cần xác minh: ngưỡng min/typ/max chính xác của V_UVLO, I_OCP, T_SD, T_HYS trong bảng Electrical Characteristics của SLVSCZ0]` | `[Dữ kiện đã xác minh]` / `[cần xác minh]` | `[2]` |
| **DRV8872DDA** | Gói **HTSOP-8 (DDA)** tích hợp **PowerPAD** tản nhiệt ở đáy; yêu cầu hàn trực tiếp pad tản nhiệt xuống vùng đồng GND kèm các thermal via trên PCB. | `[Dữ kiện đã xác minh]` | `[2]` |
| **PCF8574T** *(NXP / TI)* | Bộ mở rộng 8-bit I/O (`P0–P7`, quasi-bidirectional) qua giao tiếp I2C **Standard-mode tối đa 100 kHz**; $V_{DD} = 2,5\text{–}6,0\text{ V}$; mặc định POR là ngõ vào mức HIGH với nguồn kéo yếu nội $\sim 100\,\mu\text{A}$; dòng kéo xuống tối đa **25 mA/chân** (80 mA toàn gói); dòng chờ typ. $2,5\,\mu\text{A}$; chân **`INT`** open-drain active-LOW. | `[Dữ kiện đã xác minh]` | `[3]`, `[4]` |
| **PCF8574T** | Địa chỉ 7-bit cố định tiền tố `0100` + `A2 A1 A0` → dải **`0x20`–`0x27`** *(khi `A2=A1=A0=0` → 7-bit **`0x20`**, khung ghi 8-bit **`0x40`**)*. *(Lưu ý: bản `PCF8574A` có tiền tố `0111` → `0x38`–`0x3F`.)* | `[Dữ kiện đã xác minh]` | `[3]` |
| **PCF8574T** | Gói `T` (NXP SOT162-1): **SO16 / SOIC-16W** (thân rộng), pitch 1,27 mm, kích thước điển hình $10,2 \times 7,5\text{ mm}$. | `[Dữ kiện đã xác minh]` | `[3]` |
| **LM7805 (TO-220)** *(TI / onsemi)* | IC ổn áp tuyến tính cố định **+5 V** ($4,8\text{–}5,2\text{ V}$ @ $T_J = 25\,^\circ\text{C}$); $V_{IN(\max)} = \mathbf{35\text{ V}}$; điện áp rơi tối thiểu (dropout voltage) điển hình **2,0 V** (@ $I_O = 1,0\text{ A}$, $T_J = 25\,^\circ\text{C}$ → cần $V_{IN} \ge 7\text{ V}$). | `[Dữ kiện đã xác minh]` | `[5]`, `[6]` |
| **LM7805 (TO-220)** | Dòng ra cực đại: **1,5 A** với tản nhiệt đủ (TI `LM340/LM7805`); **1,0 A** tối thiểu (onsemi `MC7805`, có thể vượt 1,0 A khi tản nhiệt tốt). Tích hợp bảo vệ quá nhiệt, giới hạn dòng ngắn mạch, bù vùng làm việc an toàn (SOA). Khuyến nghị tụ $C_{IN} \ge 0,33\,\mu\text{F}$, $C_O \approx 0,1\,\mu\text{F}$. | `[Dữ kiện đã xác minh]` | `[5]`, `[6]` |
| **HD44780U / WC1602A** *(Hitachi / Winstar)* | LCD ký tự 16×2 (module tham chiếu **Winstar WH1602A**, controller **ST7066U** tương thích tập lệnh HD44780/KS0066): $V_{DD} = 5,0\text{ V}$ typ. ($4,5\text{–}5,5\text{ V}$), $I_{DD} = 1,2\text{ mA}$ typ., duty 1/16, kích thước $84,0 \times 44,0 \times 13,5\text{ mm}$. `[cần xác minh: datasheet riêng của mã WC1602A cho thông số dòng/áp đèn nền LED A/K]` | `[Dữ kiện đã xác minh]` / `[cần xác minh]` | `[7]`, `[8]` |
| **HD44780U** | Chế độ khởi tạo **4-bit**: chờ **>40 ms** sau khi $V_{CC}$ lên 2,7 V *(>15 ms nếu lên 4,5 V)*; gửi chuỗi `0x3` (nibble cao) 3 lần (trễ >4,1 ms, >100 µs), rồi `0x2` chuyển sang 4-bit. Sau đó gửi byte 2 nibble (cao trước, thấp sau): **`0x28`** (4-bit, 2 dòng, 5×8 dot), **`0x0C`** (bật LCD, tắt con trỏ/nhấp nháy), **`0x06`** (tăng con trỏ, không dịch màn hình), **`0x01`** (xóa màn hình, về `0x00`). Địa chỉ DDRAM: dòng 1 **`0x80`** (`0x80|0x00`), dòng 2 **`0xC0`** (`0x80|0x40`). | `[Dữ kiện đã xác minh]` | `[7]` |
| **SS34** *(Diode Schottky)* | $V_{RRM} = \mathbf{40\text{ V}}$, $V_{RMS} = 28\text{ V}$, $I_{F(AV)} = \mathbf{3,0\text{ A}}$, $I_{FSM} = 80\text{–}100\text{ A}$ (8,3 ms); điện áp rơi thuận $V_F \le \mathbf{0,50\text{ V}}$ (@ $I_F = 3,0\text{ A}, T_J = 25\,^\circ\text{C}$, theo Vishay/onsemi; biến thể thương mại SMA thường $0,50\text{–}0,55\text{ V}$ max); dòng rò $I_R \le 0,2\text{–}0,5\text{ mA}$ @ $25\,^\circ\text{C}$; $T_J = -55$ đến $+125/+150\,^\circ\text{C}$. | `[Dữ kiện đã xác minh]` | `[9]`, `[10]` |
| **SS34** | **Lưu ý gói:** Footprint trên `hardware.kicad_pcb` là **`Diode_SMD:D_SMA`** (DO-214AC). Vishay (`88751`) đóng gói `SS34` dạng **SMC (DO-214AB)**; các hãng thương mại như MDD/Diotec/Panjit `SX34` có bản 40 V/3 A dạng **SMA (DO-214AC)**. `[cần xác minh: hãng sản xuất thực tế của SS34 lắp trên mạch để khớp footprint D_SMA]` | `[Dữ kiện đã xác minh]` / `[cần xác minh]` | `[9]`, `[10]` |
| **SS8050** *(Transistor NPN, SOT-23)* | Transistor NPN (cặp đối xứng PNP: SS8550); mã in laser SOT-23 thường gặp: **`Y1`**; thứ tự chân SOT-23 nhìn từ trên: **1-B, 2-E, 3-C**. $V_{CEO} = \mathbf{25\text{ V}}$, $V_{CBO} = 40\text{ V}$, $V_{EBO} = 5\text{ V}$, $I_C = \mathbf{1,5\text{ A}}$, $P_C = \mathbf{300\text{ mW}}$ *(tùy diện tích pad PCB)*, $f_T = 100\text{ MHz}$ typ., $V_{CE(sat)} \le 0,5\text{ V}$ (@ $I_C=500\text{ mA}, I_B=50\text{ mA}$), $h_{FE}$ nhóm L (120–200), H (200–350), J (300–400) @ $V_{CE}=1\text{ V}, I_C=100\text{ mA}$. `[cần xác minh: datasheet & URL chính thức của đúng nhà sản xuất SS8050 SOT-23 dùng trên mạch]` | `[Dữ kiện đã xác minh]` / `[cần xác minh]` | `[11]` |
| **SS8050** | Phù hợp làm khóa đóng cắt phía thấp (low-side switch) điều khiển đèn nền LED LCD do tải đèn nền điển hình chỉ vài chục mA, nhỏ hơn nhiều giới hạn $I_C = 1,5\text{ A}$ và tổn hao bão hòa $V_{CE(sat)} \times I_C \ll 300\text{ mW}$. | `[Suy luận]` | `[11]` |
| **I2C-bus Specification** *(NXP UM10204 Rev. 7.0)* | Chế độ **Standard-mode (100 kHz)**: thời gian sườn lên cực đại $t_{r(\max)} = \mathbf{1000\text{ ns}}$; điện dung bus cực đại $C_{b(\max)} = \mathbf{400\text{ pF}}$; $V_{OL(\max)} = \mathbf{0,4\text{ V}}$; dòng kéo xuống tối thiểu $I_{OL(\min)} = \mathbf{3\text{ mA}}$. Lưu ý: Rev. 7.0 (10/2021) đổi thuật ngữ *master/slave* sang *controller/target*. | `[Dữ kiện đã xác minh]` | `[12]` |

### Mâu thuẫn / Khác biệt giữa các nguồn cần lưu ý khi viết

1. **Số hiệu datasheet DRV8872:** Datasheet chính hãng của DRV8872 là **`SLVSCZ0C`** `[2]`.
2. **Dòng ra cực đại của LM7805:** TI `LM340/LM7805` công bố **1,5 A** `[5]`, trong khi onsemi `MC7805` công bố mức đảm bảo tối thiểu **1,0 A** `[6]`. Nên ghi rõ biên an toàn ≤ 1,0 A nếu chưa chốt hãng sản xuất.
3. **Kiểu gói của SS34:** Tài liệu gốc Vishay (`88751`) dùng **SMC (DO-214AB)** `[9]`, còn footprint thực tế trên PCB là **`D_SMA`** (DO-214AC), khớp các biến thể `SS34`/`SX34` thương mại `[10]`.

---

## 2. Bảng chân trị điều khiển cầu H DRV8872

Theo datasheet chính hãng Texas Instruments DRV8872 (`SLVSCZ0C`) `[2]` *(chân `IN1`, `IN2` có điện trở kéo xuống nội)*:

| `IN1` | `IN2` | `OUT1` | `OUT2` | Chế độ hoạt động / Trạng thái cầu H |
| :---: | :---: | :---: | :---: | :--- |
| **0** | **0** | High-Z | High-Z | **Coast** (thả nổi); vào chế độ **Sleep** công suất thấp sau 1 ms |
| **0** | **1** | L | H | **Reverse** (quay ngược; dòng đi từ `OUT2` sang `OUT1`) |
| **1** | **0** | H | L | **Forward** (quay thuận; dòng đi từ `OUT1` sang `OUT2`) |
| **1** | **1** | L | L | **Brake** (phanh động năng / slow decay, tuần hoàn qua MOSFET nhánh thấp) |

---

## 3. Ghi chú tính toán thiết kế có thể trích dẫn

### 3.1. Tổn hao nhiệt trên IC ổn áp tuyến tính `LM7805`
$$P_d = (V_{in} - V_{out}) \times I_{load} \approx (V_{in} - 5) \times I_{load}$$
- Điều kiện duy trì ổn áp: $V_{in} \ge V_{out} + V_{dropout} \approx 5 + 2,0 = 7,0\text{ V}$ (tại $I_O = 1\text{ A}$, $T_J = 25\,^\circ\text{C}$) `[5]`, `[6]`.
- `[cần số liệu: giá trị V_in (V) và dòng tải cực đại I_load (A) nhánh 5 V trong thiết kế để thay số và đánh giá cần tản nhiệt rời hay không]`.

### 3.2. Điện áp rơi trên diode Schottky `SS34`
- Tại $I_F = 3,0\text{ A}$, $T_J = 25\,^\circ\text{C}$: $V_F \le 0,50\text{ V}$ (Vishay/onsemi) đến $0,55\text{ V}$ (biến thể SMA thương mại) `[9]`, `[10]`.
- Tổn hao công suất dẫn thuận khi bảo vệ ngược cực: $P_D = V_F \times I_{load}$.

### 3.3. Công thức `UBRR` cho USART của ATmega8L (chế độ không đồng bộ thường, `U2X = 0`)
Theo datasheet ATmega8(L) `[1]` *(ATmega8L có 1 bộ USART không đánh số `0`)*:
$$\text{BAUD} = \frac{f_{OSC}}{16\,(\text{UBRR} + 1)} \quad \Longleftrightarrow \quad \text{UBRR} = \frac{f_{OSC}}{16 \times \text{BAUD}} - 1$$
Với $f_{OSC} = 8\,000\,000\text{ Hz}$, $\text{BAUD} = 9600\text{ bps}$: $\text{UBRR} = 51,08 \rightarrow$ chọn `UBRRL = 51`, tốc độ thực $= 8\,000\,000 / (16 \times 52) \approx 9615,38\text{ bps}$, sai số $+0,16\%$.

### 3.4. Công thức tần số `SCL` của TWI trên ATmega8L (chế độ Master)
Theo datasheet ATmega8(L) `[1]`:
$$f_{SCL} = \frac{f_{CPU}}{16 + 2\,(\text{TWBR}) \cdot 4^{\text{TWPS}}}$$
Với $f_{CPU} = 8\text{ MHz}$, `TWBR = 32`, `TWPS = 0` (`TWSR = 0`): $f_{SCL} = 8\,000\,000 / (16 + 64) = 100\,000\text{ Hz} = 100\text{ kHz}$.

### 3.5. Công thức chọn điện trở kéo lên $R_p$ cho bus I2C (Standard-mode 100 kHz)
Theo mục 7.1 của NXP `UM10204` Rev. 7.0 `[12]`:
$$R_{p(\min)} = \frac{V_{DD(\max)} - V_{OL(\max)}}{I_{OL}}, \qquad R_{p(\max)} = \frac{t_r}{0,8473 \times C_b}$$
Với Standard-mode (100 kHz): $V_{OL(\max)} = 0,4\text{ V}$, $I_{OL} = 3\text{ mA}$, $t_r = 1000\text{ ns}$, $C_b \le 400\text{ pF}$ ($R_{p(\min)} \approx 1,53\text{ k}\Omega$ tại $V_{DD} = 5\text{ V}$, $R_{p(\max)} \approx 2,95\text{ k}\Omega$ tại $C_b = 400\text{ pF}$ — lưu ý nếu điện dung bus mạch thực tế nhỏ, ví dụ $C_b \le 100\text{ pF}$, thì $R_{p(\max)} \approx 11,8\text{ k}\Omega$, do đó giá trị $R_3 = R_5 = 4,7\text{ k}\Omega$ phù hợp khi $C_b \le 250\text{ pF}$).

---

## 4. Danh mục Tài liệu tham khảo (chuẩn IEEE)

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
