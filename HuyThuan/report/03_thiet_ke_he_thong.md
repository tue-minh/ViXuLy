# CHƯƠNG 3: THIẾT KẾ HỆ THỐNG PHẦN CỨNG VÀ PHẦN MỀM

Chương này trình bày thiết kế phần cứng và phần mềm của hệ thống điều khiển và giám sát tốc độ động cơ DC chổi than, nhằm đáp ứng các mục tiêu `MT1` đến `MT5` ở Chương 1. Phần cứng gồm kiến trúc tổng thể, các phương án đã so sánh, bảng phân bổ 28 chân vi điều khiển, sáu khối mạch nguyên lý và mạch in hai lớp trên KiCad. Phần mềm gồm tổ chức mô-đun, vòng lặp không chặn, máy trạng thái chế độ hoạt động, các trình điều khiển ngoại vi và hai kênh giám sát là LCD I2C và UART CLI. Các công thức nền tảng nằm ở Chương 2, nên Chương 3 chỉ dẫn lại số hiệu và dùng kết quả của chúng.

## 3.1 Kiến trúc tổng thể, lựa chọn phương án và phân bổ chân

### 3.1.1 Kiến trúc tổng thể

Hệ thống chia thành sáu khối chức năng để tách dòng công suất động cơ khỏi mạch logic nhạy nhiễu và cho phép kiểm tra từng phân hệ độc lập:

- **Nguồn:** đầu nối `J4`, diode bảo vệ ngược cực `D5` và ổn áp `LM7805`.
- **Vi điều khiển:** `ATmega8L-8P` cùng thạch anh, mạch đặt lại và đầu nối nạp ISP.
- **Công suất:** cầu H `DRV8872DDA`, mạch báo lỗi `~FAULT` và đầu nối Encoder.
- **Giao diện tại chỗ:** ba nút nhấn, bốn LED và chiết áp điều tốc.
- **Hiển thị:** LCD 16×2 qua bộ mở rộng I2C `PCF8574T`.
- **Giao tiếp:** cổng UART phục vụ giao diện dòng lệnh (UART CLI).

Vi điều khiển nhận ba nhóm tín hiệu vào. Nhóm thứ nhất là lệnh từ ba nút nhấn tích cực cao hoặc từ UART. Nhóm thứ hai là điện áp chiết áp đưa vào kênh `ADC0`. Nhóm thứ ba là xung và chiều quay từ Encoder, cùng cờ lỗi `~FAULT` tích cực thấp. Sau khi qua bộ tăng giảm tốc và kiểm tra an toàn, `Timer1` xuất hai kênh PWM 31,25 kHz trên `OC1A` và `OC1B` sang `DRV8872DDA`. Chế độ, chiều quay, chu kỳ nhiệm vụ, tốc độ và cờ lỗi được cập nhật song song lên LCD và UART. Hình 3.1 trình bày sơ đồ khối tổng thể, còn quan hệ giữa ngoại vi vi điều khiển và cầu H đã được minh họa ở Hình 2.1.

![Sơ đồ khối tổng thể hệ thống điều khiển và giám sát tốc độ động cơ DC](figures/fig_01_system_block.png)

*Hình 3.1: Sơ đồ khối tổng thể hệ thống.*

Từ Hình 3.1, hệ thống là bộ điều khiển vòng hở có giám sát tốc độ. Chiết áp, nút nhấn hoặc UART đặt chu kỳ nhiệm vụ PWM, còn Encoder chỉ phản hồi tốc độ để hiển thị và chưa nối vào vòng điều chỉnh. Cách tách này giữ phần cứng gọn và giảm rủi ro khi thử tầng công suất lần đầu. Hai đường `INT0` và `INT1` được để sẵn cho phiên bản điều khiển vòng kín PID sau này.

### 3.1.2 So sánh và lựa chọn phương án thiết kế

Mỗi lựa chọn thiết kế chính được đối chiếu với một phương án thay thế theo các yêu cầu định lượng ở Bảng 1.1, Mục 1.2. Bảng 3.1 tóm tắt kết quả so sánh.

*Bảng 3.1: So sánh các phương án thiết kế chính theo yêu cầu kỹ thuật (Bảng 1.1)*

| STT | Hạng mục | Phương án chọn | Phương án thay thế | Lý do chọn theo yêu cầu kỹ thuật |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Tầng công suất | `DRV8872DDA`: cầu H tích hợp, $V_M$ 6,5–45 V, dòng đỉnh 3,6 A, chân `nFAULT` [2] | `L298N` hoặc cầu H MOSFET rời | Đảo chiều và bảo vệ `UVLO`, `OCP`, `TSD` có sẵn trong một IC. `L298N` không có chân báo lỗi và sụt áp bão hòa lớn hơn. MOSFET rời cần mạch lái cổng phía cao và chống dẫn xuyên, làm tăng số linh kiện trên PCB hai lớp |
| 2 | Nguồn logic +5 V | `LM7805` (`U2`) đặt sau diode `D5` | Bộ giảm áp xung (buck DC-DC) | Mạch ít linh kiện và không sinh nhiễu chuyển mạch gần `ADC0` và Encoder. Đổi lại, tổn hao $P_d$ theo (2.8) tăng theo $V_{in}$ và $I_{load}$, nên cần số liệu nguồn thực tế (mục 2.5) |
| 3 | Hiển thị | `PCF8574T` qua I2C, chiếm hai chân `PC4`, `PC5` | LCD 4-bit song song | Giao tiếp song song chiếm 6 chân GPIO trong khi chỉ còn 4 chân trống (Bảng 3.2). I2C 100 kHz đủ cho khung 2×16 ký tự, tốn khoảng 27 ms cho một lần vẽ lại đầy đủ (mục 3.4.4) |
| 4 | Truy cập TWI | Điều khiển trực tiếp thanh ghi `TWBR`, `TWCR`, `TWDR` | Thư viện `<Wire.h>` | Mục tiêu `MT5` yêu cầu không dùng `<Wire.h>`. Truy cập thanh ghi tránh thêm mã thư viện và bộ đệm SRAM, đồng thời cho phép giới hạn vòng chờ `TWINT` |
| 5 | Giải mã Encoder | 1×: ngắt `INT0` ở cạnh lên kênh A, đọc mức kênh B | 4× quadrature trên cả hai kênh | Cửa sổ đo 200 ms với `ENCODER_PPR` = 330 cho sai số lượng tử dưới 1 RPM (mục 3.4.2). Giải mã 4× tăng độ phân giải nhưng nhân tần số ngắt và chiếm thêm `INT1` (Bảng 2.3) |

Ba hạng mục đầu quyết định kiến trúc phần cứng, hai hạng mục sau quyết định cách viết firmware. Phương án `LM7805` là lựa chọn còn thiếu dữ liệu định lượng nhất, nên ca kiểm thử `TC01` ở Chương 4 đo điện áp và độ gợn trên rail +5 V.

### 3.1.3 Phân bổ chân vi điều khiển

Phân bổ chân ưu tiên các chức năng chuyên dụng: `OC1A`/`OC1B` cho PWM, `INT0`/`INT1` cho Encoder, `ADC0` cho chiết áp, `PC4`/`PC5` cho TWI, `PD0`/`PD1` cho USART và `PB3`–`PB5` cho nạp ISP. Ba nút nhấn và chân `~FAULT` cùng nằm trên `PORTD`, nên một lần đọc `PIND` kèm mặt nạ bit là đủ. Bảng 3.2 liệt kê toàn bộ 28 chân theo mạng dây trên sơ đồ nguyên lý.

*Bảng 3.2: Phân bổ toàn bộ 28 chân vi điều khiển `U1` (`ATmega8L-8P`, PDIP-28)*

| Số chân | Tên chân MCU | Nhãn mạng PCB | Chức năng trong hệ thống | Ghi chú kéo lên / kéo xuống ngoài & kết nối |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `PC6/~RESET` | `NRST` | Đặt lại cứng và điều khiển khi nạp ISP | Kéo lên `R4` (10 kΩ), nút `NRST_SW`, tụ lọc `C9` (< 10 nF), nối chân 2 của `J5` |
| 2 | `PD0/RXD` | `RX_MCU` | Nhận dữ liệu UART từ máy tính/USB-UART | Nối chân 3 của đầu nối `J3` (1×3) |
| 3 | `PD1/TXD` | `TX_MCU` | Phát dữ liệu UART (log và phản hồi CLI) | Nối chân 2 của đầu nối `J3` (1×3) |
| 4 | `PD2/INT0` | `INT0` | Ngõ vào Encoder kênh A (ngắt cạnh lên) | Kéo lên ngoài `R8` (4,7 kΩ), nối chân 4 của `J1` |
| 5 | `PD3/INT1` | `INT1` | Ngõ vào Encoder kênh B (xác định chiều) | Kéo lên ngoài `R7` (4,7 kΩ), nối chân 5 của `J1`; firmware chỉ đọc mức GPIO |
| 6 | `PD4/XCK/T0` | `~FAULT` | Tín hiệu báo lỗi từ `nFAULT` của `DRV8872DDA` (active-LOW) | Kéo lên ngoài `R6` (10 kΩ); không bật pull-up nội |
| 7 | `VCC` | `+5V` | Nguồn cấp logic dương +5 V | Tụ khử nhiễu 100 nF đặt sát chân IC |
| 8 | `GND` | `GND` | Điểm tham chiếu đất chung | Nối mặt phẳng đất trên PCB |
| 9 | `PB6/XTAL1/TOSC1` | `XTAL1` | Ngõ vào dao động thạch anh 8 MHz | Nối thạch anh `Y1` và tụ tải `C1` (22 pF) xuống `GND` |
| 10 | `PB7/XTAL2/TOSC2` | `XTAL2` | Ngõ ra dao động thạch anh 8 MHz | Nối thạch anh `Y1` và tụ tải `C2` (22 pF) xuống `GND` |
| 11 | `PD5/T1` | `Run_Backward` | Nút nhấn quay ngược (`BTN_BACK_PIN`, active-HIGH); LED `D2` | Kéo xuống ngoài qua mảng `RN1` (1 kΩ); `INPUT` không pull-up nội |
| 12 | `PD6/AIN0` | `Stop` | Nút nhấn dừng / giữ để đổi chế độ (`BTN_STOP_PIN`); LED `D3` | Kéo xuống ngoài qua mảng `RN1` (1 kΩ); `INPUT` không pull-up nội |
| 13 | `PD7/AIN1` | `Run_Forward` | Nút nhấn quay thuận (`BTN_FWD_PIN`, active-HIGH); LED `D4` | Kéo xuống ngoài qua mảng `RN1` (1 kΩ); `INPUT` không pull-up nội |
| 14 | `PB0/ICP1` | — | Không sử dụng (`NC`) | Để hở trên mạch in |
| 15 | `PB1/OC1A` | `TIM1_A` | Ngõ ra PWM điều khiển chân `IN1` (chân 3) của `U4` | PWM kênh thuận do `Timer1` tạo ở 31,25 kHz |
| 16 | `PB2/SS/OC1B` | `TIM1_B` | Ngõ ra PWM điều khiển chân `IN2` (chân 2) của `U4` | PWM kênh ngược do `Timer1` tạo ở 31,25 kHz |
| 17 | `PB3/MOSI/OC2` | `MOSI` | Đường dữ liệu vào nối tiếp khi nạp ISP | Nối chân 3 của `J5` |
| 18 | `PB4/MISO` | `MISO` | Đường dữ liệu ra nối tiếp khi nạp ISP | Nối chân 6 của `J5` |
| 19 | `PB5/SCK` | `SCK` | Đường xung nhịp đồng bộ khi nạp ISP | Nối chân 4 của `J5` |
| 20 | `AVCC` | `+5V` | Nguồn cấp cho khối tương tự và ADC | Nối trực tiếp `+5V` kèm tụ khử nhiễu 100 nF |
| 21 | `AREF` | `Net-(U1-AREF)` | Chân điện áp tham chiếu ngoài của ADC | Tụ `C8` (100 nF) xuống `GND`; firmware chọn tham chiếu `AVCC` |
| 22 | `GND` | `GND` | Đất khối tương tự | Nối `GND` chung trên PCB |
| 23 | `PC0/ADC0` | `ADC0` | Đọc điện áp tương tự từ biến trở `RV1` (10 kΩ) | Tụ lọc RC `C6` (100 nF) xuống `GND` |
| 24 | `PC1/ADC1` | — | Không sử dụng (`NC`) | Để hở trên mạch in |
| 25 | `PC2/ADC2` | — | Không sử dụng (`NC`) | Để hở trên mạch in |
| 26 | `PC3/ADC3` | — | Không sử dụng (`NC`) | Để hở trên mạch in |
| 27 | `PC4/ADC4/SDA` | `SDA` | Đường dữ liệu bus TWI/I2C tới `U3` (`PCF8574T`) | Kéo lên `+5V` qua `R5` (4,7 kΩ) |
| 28 | `PC5/ADC5/SCL` | `SCL` | Đường xung nhịp bus TWI/I2C tới `U3` (`PCF8574T`) | Kéo lên `+5V` qua `R3` (4,7 kΩ) |

Bảng 3.2 có bốn chân bỏ trống là `PB0`, `PC1`, `PC2` và `PC3`. Số chân này đủ chỗ cho cảm biến dòng, cảm biến nhiệt độ hoặc công tắc hành trình khi mở rộng. Firmware không bật điện trở kéo lên nội của `PD2` đến `PD7`, nên mức logic do mạng điện trở ngoài quyết định hoàn toàn. Cách này tránh xung đột mức áp khi nút nhấn hoặc ngõ ra hở máng nối với mạch logic 5 V.

## 3.2 Thiết kế mạch nguyên lý từng khối

Sơ đồ nguyên lý được vẽ trên KiCad tại `hardware/hardware.kicad_sch` và chia thành sáu khối ở các mục 3.2.1 đến 3.2.6. Hình 3.2 là toàn trang sơ đồ, Bảng 3.3 tóm tắt linh kiện từng khối và mục 3.2.7 kiểm tra các giá trị chủ chốt.

[Hình 3.2: Xuất toàn trang sơ đồ nguyên lý từ hardware/hardware.kicad_sch]

*Hình 3.2: Sơ đồ nguyên lý mạch tổng thể thiết kế trên KiCad.*

### 3.2.1 Khối nguồn và bảo vệ ngược cực

Điện áp một chiều vào qua đầu nối `J4` và diode Schottky `D5` (`SS34`, 40 V, 3,0 A) để chống đấu ngược cực [9], [10]. Diode Schottky có điện áp rơi thuận $V_F \le 0,50\text{–}0,55\text{ V}$ tại $I_F = 3,0\text{ A}$ và $T_J = 25\,^\circ\text{C}$, thấp hơn mức 0,7–1,0 V của diode silic thông thường [9], [10]. Nhờ vậy tổn hao và sụt áp trước tầng ổn áp đều giảm.

Footprint của `D5` trên `hardware/hardware.kicad_pcb` là `Diode_SMD:D_SMA`, tương ứng gói DO-214AC của các mã `SS34` và `SX34` [10]. Tài liệu Vishay `88751` lại dùng gói SMC, tức DO-214AB [9]. Hãng sản xuất thực tế của `D5` chưa được xác định, nên cần đối chiếu mã hãng với footprint trước khi hàn lắp, như đã nêu ở mục 2.5.

Tụ hóa `C12` (100 µF) trên rail `VCC` hấp thụ xung dòng đóng cắt của cầu H và hạn chế sụt áp. `U2` (`LM7805`, vỏ TO-220) nhận điện áp từ rail này và cấp +5 V cho khối logic [5], [6]. Hai tụ `C5` và `C7` (10 µF, `C_0603`) mang cờ DNP trên sơ đồ nên không được lắp trên PCB. Rail +5 V được lọc bằng ba tụ gốm 100 nF là `C3`, `C4` và `C10`, còn rail `VCC` có thêm tụ `C11` 100 nF.

Datasheet khuyến nghị tụ ngõ vào $C_{\text{IN}} \ge 0,33\text{ µF}$ và tụ ngõ ra $C_O \approx 0,1\text{ µF}$ đặt sát chân IC [5], [6]. Về giá trị, `C12` thỏa điều kiện ngõ vào và ba tụ 100 nF thỏa điều kiện ngõ ra. Độ gợn và độ ổn định của rail +5 V được kiểm tra trong ca `TC01` ở Chương 4. LED `D1` báo có nguồn +5 V, mắc nối tiếp một nhánh 1 kΩ của mảng `RN1`, nên dòng LED khoảng 3 mA với $V_F$ cỡ 2 V.

### 3.2.2 Khối vi điều khiển trung tâm và mạch nạp ISP

`U1`, tức `ATmega8L-8P` gói PDIP-28, hoạt động ở +5 V với thạch anh ngoài `Y1` 8 MHz nối vào `PB6/XTAL1` và `PB7/XTAL2`. Hai tụ tải `C1` và `C2` (22 pF) nối từ mỗi chân thạch anh xuống `GND` để mạch dao động Pierce bên trong chip hoạt động ổn định [1]. Thạch anh ngoài ổn định hơn bộ dao động RC nội. Nhờ đó tốc độ baud UART, tần số PWM, tần số TWI và cửa sổ đo Encoder cùng bám theo một nguồn xung nhịp 8 MHz.

Mạch đặt lại gồm nút `NRST_SW` kéo chân `NRST` xuống `GND`, điện trở kéo lên `R4` (10 kΩ) và tụ lọc `C9` ghi giá trị dưới 10 nF trên sơ đồ. Tụ đặt lại lớn làm mạch nạp ISP khó kéo nhanh `~RESET` xuống mức thấp, nên `C9` được giữ dưới 10 nF.

Đầu nối nạp `J5` (`Debug_ISP`, 2×3) dùng thứ tự chân tùy chỉnh: chân 1 `GND`, chân 2 `NRST`, chân 3 `MOSI`, chân 4 `SCK`, chân 5 `Net-(J5-Pin_5)` và chân 6 `MISO`. Thứ tự này khác chuẩn AVR ISP 6 chân, nên cần đối chiếu kỹ dây nạp trước khi cắm. Chân 5 nối tới `+5V` qua cầu hàn `JP2`, mở mặc định để cách ly `+5V` khỏi `J5`. Chỉ hàn chập `JP2` khi cần cấp nguồn từ bộ nạp, và phải tháo nguồn ở `J4` để tránh xung đột nguồn.

### 3.2.3 Khối công suất cầu H `DRV8872DDA` và mạch giao tiếp Encoder

`U4` (`DRV8872DDA`, gói `HTSOP-8-1EP` có PowerPAD) là IC cầu H đơn, nhận $V_M$ từ 6,5 V đến 45 V, dòng đỉnh 3,6 A và tần số PWM đến 100 kHz [2]. Tần số 31,25 kHz của firmware nằm trong dải này. Các chân của `U4` được nối như sau:

- **Chân 1, 7 và 9:** nối `GND`, trong đó chân 9 là PowerPAD.
- **Chân 2 (`IN2`):** nối `TIM1_B`, tức `PB2/OC1B`.
- **Chân 3 (`IN1`):** nối `TIM1_A`, tức `PB1/OC1A`.
- **Chân 4 (`nFAULT`):** nối `PD4`, kéo lên `+5V` qua `R6` 10 kΩ.
- **Chân 5 (`VM`):** nối `VCC`.
- **Chân 6 và chân 8:** `OUT1` nối `M1` và `OUT2` nối `M2` ra động cơ.

Hai chân `IN1` và `IN2` có điện trở kéo xuống nội [2], nên cầu H ở trạng thái thả trôi khi vi điều khiển đang reset hoặc các chân ở trạng thái trở kháng cao. Chân `nFAULT` là ngõ ra hở máng, chỉ kéo xuống mức thấp khi có `UVLO`, `OCP` hoặc `TSD` [2]. Vì vậy `R6` bắt buộc phải có để tạo mức cao khi không lỗi.

Đầu nối `J1` (6 chân) gom đường ra động cơ và Encoder: chân 1 `M1`, chân 2 `M2`, chân 3 `GND`, chân 4 `INT0`, chân 5 `INT1` và chân 6 `+5V`. Điện trở `R8` và `R7` (4,7 kΩ) kéo lên `INT0`/`PD2` và `INT1`/`PD3`, tương thích cả Encoder cực thu hở lẫn push-pull.

### 3.2.4 Khối nút nhấn, LED chỉ thị và biến trở điều tốc

Ba nút `Run_Forward`, `Stop` và `Run_Backward` mắc tích cực cao: khi nhấn, +5 V đóng vào `PD7`, `PD6` và `PD5`. Mảng `RN1` (4×1 kΩ) giữ ba chân này ở mức thấp khi nhả nút và dành nhánh còn lại làm điện trở hạn dòng cho `D1`. Với 1 kΩ, mỗi nút kéo khoảng 5 mA khi nhấn, và điện trở kéo xuống nhỏ giúp chống nhiễu cảm ứng từ dây động cơ.

Ba LED `D2`, `D3` và `D4` nối từ `PD5`, `PD6` và `PD7` qua mảng `RN2` (4×4,7 kΩ) xuống `GND`, để báo nút `Run_Backward`, `Stop` và `Run_Forward` đang được nhấn. Nhánh thứ tư của `RN2`, ở chân 4–5, bỏ trống. Với $V_F$ khoảng 1,8–2,2 V, mỗi LED nhận khoảng 0,6–0,7 mA, đủ quan sát trong nhà và ít tải cho `LM7805`.

Chiết áp `RV1` (10 kΩ) làm cầu phân áp giữa `+5V` và `GND` rồi đưa vào `PC0/ADC0`. Tụ `C6` (100 nF) từ `ADC0` xuống `GND` tạo bộ lọc RC thông thấp thụ động. Ở vị trí giữa chiết áp, điện trở nguồn tương đương là 2,5 kΩ, nên tần số cắt lớn nhất khoảng 637 Hz.

### 3.2.5 Khối hiển thị LCD 16×2 giao tiếp I2C

Màn hình `DS1` (`WC1602A`, 16×2 ký tự) tương thích bộ điều khiển `HD44780U` và `ST7066U` [7], [8]. Bộ mở rộng 8-bit `U3` (`PCF8574T`, vỏ SOIC-16W) điều khiển `DS1` qua I2C nên chỉ tốn hai chân `PC4` và `PC5` [3], [4]. Ba chân `A0`, `A1`, `A2` nối `GND`, nên địa chỉ 7-bit là `0x20` (khung ghi 8-bit `0x40`) [3]. Điện trở `R5` kéo lên `SDA` và `R3` kéo lên `SCL`, cùng giá trị 4,7 kΩ, giữ mức cao cho bus hở máng. Biến trở tinh chỉnh `RV2` (10 kΩ) cấp điện áp cho chân `VO` để chỉnh độ tương phản.

Đèn nền LCD do transistor NPN `Q1` (`SS8050`, SOT-23) đóng cắt phía thấp [11]. Cực nền của `Q1`, tức chân 1, nối `P3` (`BL`) của `U3`. Cực phát ở chân 2 nối `GND`, còn cực góp ở chân 3 nối cực âm `K`, tức chân 16 của `DS1`. Điện trở `R2` (4,7 kΩ) kéo `P3` lên `+5V` và cấp dòng nền khoảng $(5 - 0,7)/4700 \approx 0,91\text{ mA}$. Cực dương đèn nền, tức chân 15 của `DS1`, nhận +5 V qua điện trở `R1` 100 Ω và cầu hàn `JP1`. `JP1` mở mặc định nên phải được hàn chập khi lắp, nếu không đèn nền không sáng.

Dùng `Q1` rời tách dòng đèn nền, thường vài chục mA, khỏi ngõ ra bán song hướng của `PCF8574T`. Ngõ ra này chỉ kéo xuống tối đa 25 mA mỗi chân và 80 mA toàn chip [3], nên IC mở rộng luôn làm việc trong vùng an toàn.

### 3.2.6 Khối giao tiếp UART

Khối giao tiếp nối tiếp được đưa ra đầu nối 3 chân `J3` (1×3): chân 1 `GND`, chân 2 `TX_MCU` nối `PD1/TXD` và chân 3 `RX_MCU` nối `PD0/RXD`. Mức logic TTL 5 V cho phép cắm mạch chuyển đổi USB-UART rời như CH340, CP2102 hoặc FT232. Bo mạch nhờ đó không cần IC giao tiếp USB, diện tích PCB nhỏ hơn và tránh được nhiễu xung nhịp USB. Khi kết nối, cần đấu chéo `TX_MCU` vào chân `RX` và `RX_MCU` vào chân `TX` của bộ chuyển đổi, đồng thời nối chung `GND`.

*Bảng 3.3: Tóm tắt các khối mạch nguyên lý và linh kiện chính (BOM đầy đủ 44 linh kiện ở Bảng A.1, Phụ lục A)*

| STT | Khối chức năng | Ký hiệu & linh kiện chính | Giá trị / Mã linh kiện | Vai trò kỹ thuật |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Nguồn & bảo vệ ngược cực | `J4`, `D5`, `U2`, `C12`, `C3`/`C4`/`C10`, `C11`, `C5`/`C7`, `D1` | `SS34`, `LM7805`, `C12` 100 µF, 100 nF, `C5`/`C7` 10 µF (DNP, không lắp), LED + `RN1` (1 kΩ) | Chống ngược cực, ổn áp +5 V, lọc nguồn động cơ và khử nhiễu cao tần |
| 2 | Vi điều khiển & nạp ISP | `U1`, `Y1`, `C1`, `C2`, `C8`, `NRST_SW`, `R4`, `C9`, `J5`, `JP2` | `ATmega8L-8P`, 8 MHz, 22 pF, 100 nF (`AREF`), 10 kΩ, < 10 nF | Xử lý trung tâm, tạo xung nhịp, lọc `AREF`, đặt lại và nạp chương trình ISP |
| 3 | Cầu H & giao tiếp Encoder | `U4`, `R6`, `J1` (6 chân), `R8`, `R7` | `DRV8872DDA`, 10 kΩ, 4,7 kΩ | Lái động cơ DC, kéo lên `~FAULT`, đấu nối `M1`/`M2` và kéo lên xung Encoder |
| 4 | Nút nhấn, LED & biến trở | `Run_Forward`, `Stop`, `Run_Backward`, `RN1`, `D2`–`D4`, `RN2`, `RV1`, `C6` | `RN1` (4×1 kΩ), `RN2` (4×4,7 kΩ), 10 kΩ, 100 nF | Điều khiển tại chỗ active-HIGH, chỉ thị nút nhấn và đặt tốc độ tương tự có lọc RC |
| 5 | Hiển thị LCD I2C | `U3`, `R3`, `R5`, `DS1`, `RV2`, `JP1`, `R1`, `Q1`, `R2` | `PCF8574T` (`0x20`), 4,7 kΩ, `WC1602A`, 10 kΩ, 100 Ω, `SS8050` | Giao tiếp I2C điều khiển LCD 4-bit, chỉnh tương phản và đóng cắt đèn nền |
| 6 | Giao tiếp UART | `J3` (1×3) | `1:GND`, `2:TX_MCU`, `3:RX_MCU` | Kết nối bộ chuyển đổi USB-UART ngoài phục vụ CLI và ghi log |

### 3.2.7 Tính toán và kiểm chứng giá trị linh kiện

Một số giá trị linh kiện được kiểm lại bằng công thức trong datasheet để làm rõ điều kiện làm việc an toàn.

**Điện trở kéo lên bus I2C, `R3` và `R5` = 4,7 kΩ:** Theo (2.6) ở mục 2.4.1, biên dưới $R_{p(\min)} \approx 1,53\text{ k}\Omega$ nhỏ hơn 4,7 kΩ, nên điều kiện dòng kéo xuống được thỏa. Biên trên phụ thuộc điện dung bus $C_b$. Để $R_{p(\max)} \ge 4,7\text{ k}\Omega$ ở chế độ 100 kHz, điện dung bus phải thỏa (3.1):

$$C_b \le \frac{t_{r(\max)}}{0,8473 \times R_p} = \frac{1000 \times 10^{-9}}{0,8473 \times 4700} \approx 251\text{ pF} \tag{3.1}$$

trong đó $t_{r(\max)} = 1000\text{ ns}$ theo `UM10204` [12] và $R_p = 4,7\text{ k}\Omega$. Bo mạch chỉ có một thiết bị `PCF8574T` đặt gần vi điều khiển, nên $C_b$ ước tính dưới 100 pF, ứng với $R_{p(\max)} \approx 11,8\text{ k}\Omega$. Giá trị 4,7 kΩ vì vậy thỏa chuẩn I2C 100 kHz, miễn là không thêm cáp dài hay thiết bị song song làm $C_b$ vượt 251 pF.

**Điện trở hạn dòng đèn nền (`R1` = 100 Ω):** Khi `P3` ở mức cao, `Q1` dẫn bão hòa với $V_{CE(\text{sat})} \le 0,5\text{ V}$ tại $I_C = 500\text{ mA}$ và $I_B = 50\text{ mA}$ [11]. Ở dòng vài chục mA, giá trị thực nhỏ hơn nhiều. Dòng qua đèn nền xấp xỉ theo (3.2):

$$I_{\text{BL}} = \frac{V_{DD} - V_{F,\text{BL}} - V_{CE(\text{sat})}}{R_1} \tag{3.2}$$

trong đó $V_{DD} = 5,0\text{ V}$, $R_1 = 100\text{ }\Omega$ và $V_{F,\text{BL}}$ là điện áp thuận của cụm LED nền. Thông số này chưa có trong tài liệu của mã `WC1602A`, nên báo cáo chưa thay số cho (3.2); nội dung đã được ghi nhận ở mục 2.5. Transistor `SS8050` chịu $I_C = 1,5\text{ A}$ và $P_C = 300\text{ mW}$ [11], dư biên an toàn cho đèn nền 16×2 tiêu thụ vài chục mA.

**Tổn hao nhiệt trên `U2` và `D5`:** Công suất tiêu tán của `LM7805` và `SS34` tính theo hai công thức tổn hao ở mục 2.5. Để giữ đúng 5 V, điện áp sau `D5` phải đạt tối thiểu 7,0 V, tức nguồn tại `J4` cần từ khoảng 7,5 V trở lên. Giới hạn trên của ngõ vào `LM7805` là 35 V [5], [6]. Dòng ra tối đa là 1,5 A theo TI [5] và tối thiểu đảm bảo 1,0 A theo onsemi [6], nên thiết kế giữ dòng tải dưới 1,0 A. Việc tính $P_d$ và quyết định gắn tản nhiệt cho `U2` chờ số liệu nguồn thực tế đã nêu ở mục 2.5.

## 3.3 Thiết kế mạch in PCB

Mạch in hai lớp `F.Cu` và `B.Cu` được thiết kế tại `hardware/hardware.kicad_pcb`. Bo mạch có kích thước 85,00 mm × 85,68 mm, gồm 44 dấu chân linh kiện, 415 đoạn mạch và 64 lỗ xuyên. Bộ Gerber và tệp khoan nằm tại `hardware/HuyThuan_Gerber/HuyThuan.zip`. Độ rộng đường mạch được chia theo chức năng:

- **0,4 mm:** 303 đoạn mạch tín hiệu.
- **1,0 mm:** 107 đoạn mạch nguồn và `GND`.
- **2,0 mm:** 5 đoạn đường công suất chính.

Hồ sơ hiện chưa có độ dày đồng gia công `[cần số liệu: độ dày đồng gia công, oz]` và kết quả kiểm tra quy tắc `[cần số liệu: số lỗi và số cảnh báo ERC, DRC trên KiCad]`. Bố trí linh kiện và đi dây theo bốn nguyên tắc nhằm giảm nhiễu điện từ và tản nhiệt cho tầng công suất:

- **Tách vùng công suất và vùng tín hiệu nhạy:** Đường dòng lớn và sườn chuyển mạch nhanh gồm `M1`, `M2`, `VCC` và tụ `C12` được gom gần `J1`, `J4` ở biên bo mạch. Chúng cách xa thạch anh `Y1`, đường `ADC0`, bus I2C và cặp xung Encoder. Đường `TIM1_A`, `TIM1_B` từ `U1` đến `U4` được giữ ngắn để hạn chế phát xạ ở sóng mang 31,25 kHz.
- **Tản nhiệt cho `DRV8872DDA`:** Gói `HTSOP-8-1EP` có PowerPAD ở mặt đáy, nên vùng đồng dưới `U4` nối xuống lớp đất rộng kèm các lỗ xuyên nhiệt để dẫn nhiệt sang mặt đối diện [2]. Giải pháp này giảm nhiệt trở $R_{\theta JA}$ và hạn chế kích hoạt nhầm `TSD` khi động cơ chạy gần dòng định mức.
- **Đặt tụ sát chân cấp nguồn:** Các tụ 100 nF `C3`, `C4`, `C10`, `C11` đặt gần chân nguồn của IC, còn `C8` và `C6` đặt gần `AREF` và `ADC0`. Cặp tụ 22 pF `C1`, `C2` đặt gần chân thạch anh. Cách đặt này thu hẹp vòng dòng cao tần và giữ phẳng điện áp tham chiếu cho ADC.
- **Thuận tiện thao tác:** Ba nút nhấn, LED `D1`–`D4`, chiết áp `RV1`, đầu nối UART `J3` và đầu nối nạp `J5` hướng ra cạnh bo mạch. Màn hình `DS1` dễ quan sát và dây động cơ không vướng thao tác.

Hình 3.3 là bản vẽ bố trí 2D hai lớp và Hình 3.4 là mô hình 3D của bo mạch.

[Hình 3.3: Xuất bố trí mạch in hai lớp từ hardware/hardware.kicad_pcb]

*Hình 3.3: Bản vẽ bố trí mạch in PCB 2 lớp (`F.Cu`, `B.Cu`).*

[Hình 3.4: Kết xuất mô hình 3D bo mạch từ KiCad 3D Viewer]

*Hình 3.4: Mô hình 3D bo mạch PCB.*

## 3.4 Thiết kế kiến trúc phần mềm (Firmware)

### 3.4.1 Tổ chức mô-đun và cấu trúc dữ liệu

`ATmega8L-8P` có 8 KB Flash, trong đó 7680 B dành cho ứng dụng sau bootloader MiniCore, và 1024 B SRAM [1]. Firmware vì vậy gồm năm mô-đun cùng tệp điều phối `main.cpp`, dùng số nguyên độ rộng cố định của `stdint.h` và truy cập ngoại vi ở mức thanh ghi. Mã nguồn không dùng `float`, `double`, `String` hay `<Wire.h>`. Vai trò từng tệp như sau:

- **`include/config.h`:** hằng số định thời, tham số tinh chỉnh, ánh xạ bit chân I/O và các kiểu dữ liệu chung như `ControlMode`, `MotorDir`, `SystemState`, `UartCmdType`, `UartCmd`.
- **`src/motor_control.cpp` và `include/motor_control.h`:** `Timer1` Fast PWM 8-bit, ngõ vào `~FAULT`, `ISR(INT0_vect)` đếm xung Encoder, tính RPM nguyên tử, đọc `ADC0` kèm lọc EMA và vùng chết `POT_DEADBAND_PCT`.
- **`src/buttons.cpp` và `include/buttons.h`:** quét ba nút nhấn tích cực cao, chống dội 30 ms và phân biệt nhấn ngắn với nhấn giữ 1500 ms của nút `Stop`.
- **`src/lcd_i2c.cpp` và `include/lcd_i2c.h`:** trình điều khiển TWI phần cứng 100 kHz có giới hạn vòng chờ, khởi tạo `HD44780U` 4-bit qua `PCF8574T` và bỏ qua khung hình không đổi.
- **`src/uart_cli.cpp` và `include/uart_cli.h`:** USART 9600 bps 8N1, bộ đệm dòng lệnh không chặn 24 B, bộ phân tích tám lệnh, chuỗi trợ giúp trong Flash và ghi log trạng thái định kỳ.
- **`src/main.cpp`:** hàm `setup()`, vòng lặp `loop()` theo `millis()`, máy trạng thái chế độ, chốt lỗi `~FAULT` và bộ tăng giảm tốc.

Dữ liệu giữa các mô-đun được trao đổi qua ba cấu trúc:

1. **`SystemState`:** lưu `mode` (`MODE_POT` hoặc `MODE_BTN`), `dir`, `signed_pct` từ −100 đến +100, `duty_pct` từ 0 đến 100, `rpm` có dấu, cờ chốt lỗi `fault` và cờ log `log_enabled`.
2. **`ButtonEvents`:** gồm hai cờ mức đã chống dội `fwd_held`, `back_held` và bốn cờ xung một chu kỳ `fwd_press`, `back_press`, `stop_short`, `mode_toggle`.
3. **`UartCmd`:** gồm `type` kiểu `UartCmdType` có chín giá trị từ `CMD_NONE` đến `CMD_HELP`, và `value` kiểu `int8_t` từ −100 đến +100 cho lệnh `CMD_SET_SPEED`.

Hình 3.5 là lưu đồ vòng lặp không chặn trong `main.cpp`, và Hình 3.6 là máy trạng thái chế độ hoạt động kèm xử lý lỗi.

![Lưu đồ thuật toán vòng lặp không chặn trong firmware](figures/fig_02_firmware_flow.png)

*Hình 3.5: Lưu đồ thuật toán vòng lặp không chặn trong firmware.*

![Sơ đồ máy trạng thái các chế độ hoạt động và xử lý lỗi](figures/fig_03_mode_state_machine.png)

*Hình 3.6: Sơ đồ máy trạng thái các chế độ hoạt động và xử lý lỗi.*

Hình 3.5 cho thấy thứ tự ưu tiên trong `loop()`. Kiểm tra `~FAULT` đứng đầu để cắt công suất trước mọi thao tác khác. Tiếp theo là sự kiện nút nhấn, lệnh UART, rồi bốn bộ định thời độc lập `t_rpm`, `t_ramp`, `t_lcd` và `t_log`. Hình 3.6 mô tả chuyển chế độ bảo toàn giá trị ngõ ra (bumpless transfer) khi thực thi `CMD_TOGGLE_MODE`. Từ `MODE_POT` sang `MODE_BTN`, firmware gán `btn_target = out` để giữ mức PWM tức thời thay vì giật về 0 %. Chiều ngược lại, firmware giữ chiều quay hiện hành theo dấu của `out` rồi ramp dần về vị trí chiết áp. Khi khởi động, hệ thống ở `MODE_POT` với `pot_dir = DIR_STOP`, nên động cơ không tự quay dù chiết áp đang vặn cao.

### 3.4.2 Mô-đun điều khiển động cơ, Encoder và ADC (`motor_control.cpp`)

**Tạo PWM bằng `Timer1`:** Hàm `motor_init()` cấu hình `Timer1` ở chế độ Fast PWM 8-bit với `TOP = 255` và hệ số chia $N = 1$. Theo (2.2) với $f_{\text{CPU}} = 8\text{ MHz}$, tần số sóng mang là 31,25 kHz, ứng với $T_{\text{PWM}} = 32\text{ µs}$ và nằm trên ngưỡng nghe của tai người. Dạng sóng ở hai chu kỳ nhiệm vụ minh họa được vẽ ở Hình 2.2. Ở trạng thái khởi tạo, `COM1A1` và `COM1B1` đều tắt còn `PB1`, `PB2` ở mức thấp.

Chu kỳ nhiệm vụ `D%` từ 0 đến 100 được quy đổi sang thanh ghi so sánh `OCR1A` hoặc `OCR1B` bằng phép nhân nguyên trước khi chia, nhằm giữ độ chính xác tối đa theo (3.3):

$$\text{OCR} = \left\lfloor \frac{D_{\%} \times 255}{100} \right\rfloor \tag{3.3}$$

trong đó $D_{\%}$ là chu kỳ nhiệm vụ đặt, tính bằng phần trăm. Hàm `motor_drive()` (Đoạn mã 3.1) chỉ kết nối một kênh `OC1A` hoặc `OC1B` theo chiều quay, còn chân kia luôn giữ mức thấp. Cách này loại trừ nguy cơ dẫn xung đột ở hai ngõ vào `IN1`, `IN2`. Khi `duty == 0`, cả hai bit `COM1A1`, `COM1B1` bị ngắt và `PB1 = PB2 = 0`, tương ứng chế độ thả trôi của `DRV8872DDA` [2].

```cpp
// Trich tu firmware/src/motor_control.cpp (dong 56-74)
void motor_drive(int8_t signed_pct)
{
    uint8_t duty = signed_pct < 0 ? -signed_pct : signed_pct;
    if (duty > 100) duty = 100;
    uint8_t ocr = (uint16_t)duty * 255 / 100;

    if (duty == 0) {
        TCCR1A = (1 << WGM10);
        PORTB &= ~((1 << MOTOR_IN1_PIN) | (1 << MOTOR_IN2_PIN));
    } else if (signed_pct > 0) {
        PORTB &= ~(1 << MOTOR_IN2_PIN);
        OCR1A = ocr;
        TCCR1A = (1 << WGM10) | (1 << COM1A1);
    } else {
        PORTB &= ~(1 << MOTOR_IN1_PIN);
        OCR1B = ocr;
        TCCR1A = (1 << WGM10) | (1 << COM1B1);
    }
}
```

*Đoạn mã 3.1: Hàm xuất tín hiệu PWM và chọn chiều quay an toàn (`motor_drive`).*

**Đo tốc độ Encoder qua ngắt ngoài `INT0`:** Chân `PD2` (`ENC_A_PIN`) bật ngắt ngoài theo cạnh lên, với `ISC01 = ISC00 = 1` trong `MCUCR` và `INT0` được bật trong `GICR`. Tại mỗi cạnh lên kênh A, `ISR(INT0_vect)` đọc mức `PD3` (`ENC_B_PIN`) để tăng hoặc giảm biến `volatile int16_t enc_ticks`. Với `ENCODER_INVERT_DIR = 0`, mức B thấp làm `enc_ticks` tăng và mức B cao làm giảm, như minh họa ở Hình 2.2. Firmware chỉ giải mã 1× ở cạnh lên kênh A và không dùng giải mã 4× quadrature (Bảng 2.3). Chân `PD3` vì vậy chỉ là chân vào số thông thường.

Hàm `motor_rpm_sample()` (Đoạn mã 3.2) đọc rồi xóa `enc_ticks` trong vùng tới hạn: lưu `SREG`, gọi `cli()` và khôi phục `SREG`. Thao tác nguyên tử là bắt buộc vì AVR 8-bit đọc biến `int16_t` qua nhiều chu kỳ máy, và `ISR(INT0_vect)` có thể chen giữa hai nửa 8-bit. RPM được tính bằng số nguyên 32-bit theo (2.3). Với `ENCODER_PPR` = 330 và $T_s = 200\text{ ms}$, mỗi xung ứng với 60 000/66 000 = 10/11 ≈ 0,909 RPM. Phép chia nguyên cắt phần lẻ, nên 1 xung cho 0 RPM, 11 xung cho đúng 10 RPM và 100 xung cho 90 RPM thay vì 90,91 RPM. Sai số lượng tử vì vậy nhỏ hơn 1 RPM mỗi lần đo, và firmware không cần thư viện dấu phẩy động.

**Đọc `ADC0` và lọc EMA dịch bit:** ADC dùng tham chiếu `AVCC` với `REFS0 = 1` và hệ số chia `clk/128` với `ADPS2:0 = 7`. Xung nhịp ADC là 62,5 kHz, nằm trong dải 50–200 kHz mà datasheet khuyến nghị để đạt độ phân giải 10-bit [1]. Bộ lọc là dạng số nguyên của (2.4). Biến tích lũy `pot_acc` lưu giá trị nhân $2^s$ với `POT_SMOOTH_SHIFT` $s = 2$, tức $\alpha = 1/4$, và được khởi tạo bằng `adc_read() << 2` để đầu ra hội tụ ngay khi cấp nguồn. Mỗi chu kỳ 50 ms, firmware cập nhật theo (3.4):

$$\text{pot\_acc}[k] = \text{pot\_acc}[k-1] - \left\lfloor \frac{\text{pot\_acc}[k-1]}{2^s} \right\rfloor + x[k], \qquad \text{adc}[k] = \left\lfloor \frac{\text{pot\_acc}[k]}{2^s} \right\rfloor \tag{3.4}$$

trong đó $x[k]$ là mẫu ADC 10-bit ở chu kỳ $k$. Phép ép kiểu `uint32_t` trong biểu thức `adc * 100 / 1023` ngăn tràn số nguyên 16-bit, vì 1023 × 100 = 102 300 lớn hơn 65 535.

Hằng `POT_DEADBAND_PCT` = 2 được định nghĩa bằng `#define` ở dòng 5 của `firmware/src/motor_control.cpp`, không nằm trong `config.h`. Mọi giá trị không vượt quá 2 % bị ép về 0 %. Động cơ nhờ vậy không rít hay rung khi chiết áp ở cuối hành trình còn điện áp dư nhỏ do điện trở tiếp xúc.

```cpp
// Trich tu firmware/src/motor_control.cpp (dong 81-100)
int16_t motor_rpm_sample(void)
{
    uint8_t sreg = SREG;
    cli();
    int16_t ticks = enc_ticks;
    enc_ticks = 0;
    SREG = sreg;

    // rpm = ticks / PPR * (60000 / ENCODER_SAMPLE_MS)
    return (int16_t)((int32_t)ticks * 60000L / (ENCODER_PPR * (int32_t)ENCODER_SAMPLE_MS));
}

uint8_t pot_read_pct(void)
{
    pot_acc = pot_acc - (pot_acc >> POT_SMOOTH_SHIFT) + adc_read();
    uint16_t adc = pot_acc >> POT_SMOOTH_SHIFT;

    uint8_t pct = (uint32_t)adc * 100 / 1023;
    return pct <= POT_DEADBAND_PCT ? 0 : pct;
}
```

*Đoạn mã 3.2: Đọc xung Encoder nguyên tử và lọc EMA biến trở bằng dịch bit (`motor_rpm_sample`, `pot_read_pct`).*

### 3.4.3 Mô-đun xử lý nút nhấn (`buttons.cpp`)

Hàm `buttons_init()` đặt `PD5`, `PD6`, `PD7` làm ngõ vào không bật pull-up nội, vì mảng `RN1` đã kéo xuống ngoài. Trong mỗi vòng `loop()`, `buttons_update()` (Đoạn mã 3.3) chống dội cả ba nút bằng mặt nạ bit với `BTN_DEBOUNCE_MS` = 30 ms. Trạng thái `stable` chỉ đổi khi giá trị thô `raw` giữ nguyên ít nhất 30 ms.

```cpp
// Trich tu firmware/src/buttons.cpp (dong 29-47)
    if (raw != last_raw) {
        last_raw = raw;
        raw_changed_ms = now;
    } else if (raw != stable && now - raw_changed_ms >= BTN_DEBOUNCE_MS) {
        stable = raw;
    }

    uint8_t stop_now  = stable & (1 << BTN_STOP_PIN);
    uint8_t stop_prev = prev   & (1 << BTN_STOP_PIN);

    if (stop_now && !stop_prev) {
        stop_down_ms = now;
        stop_hold_fired = 0;
    } else if (stop_now && !stop_hold_fired && now - stop_down_ms >= BTN_STOP_HOLD_MS) {
        stop_hold_fired = 1;
        ev->mode_toggle = 1;
    } else if (!stop_now && stop_prev && !stop_hold_fired) {
        ev->stop_short = 1;
    }
```

*Đoạn mã 3.3: Cơ chế chống dội 30 ms và phân biệt nhấn ngắn/nhấn giữ nút `Stop` (`buttons_update`).*

Với nút `Stop`, cờ `stop_hold_fired` bảo đảm sự kiện `mode_toggle` chỉ phát một lần mỗi lượt giữ khi đạt `BTN_STOP_HOLD_MS` = 1500 ms. Khi nhả nút sau lúc đã đổi chế độ, điều kiện `!stop_hold_fired` sai nên `stop_short` bị chặn. Động cơ nhờ đó không dừng đột ngột ngay sau khi chuyển chế độ. Nhấn ngắn dưới 1500 ms làm `main.cpp` gọi lần lượt `CMD_STOP` và `CMD_CLEAR_FAULT`, nên nút `Stop` xóa được chốt lỗi khi `~FAULT` đã về mức cao.

Nút `Run_Forward` và `Run_Backward` cung cấp hai loại tín hiệu. Cạnh lên `fwd_press`, `back_press` dùng để đảo chiều ở `MODE_POT` hoặc tăng bước đầu ở `MODE_BTN`. Mức giữ `fwd_held`, `back_held` dùng để cộng hoặc trừ `btn_target` mỗi 50 ms. Nhấn đồng thời cả hai nút tự hủy nhờ điều kiện `b.fwd_press != b.back_press` và điều kiện loại trừ ở mức giữ.

### 3.4.4 Mô-đun hiển thị LCD I2C (`lcd_i2c.cpp`)

Trình điều khiển LCD dùng trực tiếp khối TWI phần cứng và không dùng `<Wire.h>`. Hàm `lcd_i2c_init()` nạp `TWBR = 32` và `TWSR = 0`, cho $f_{\text{SCL}} = 100\text{ kHz}$ theo (2.5) với $f_{\text{CPU}} = 8\text{ MHz}$ [1]. Mọi vòng chờ cờ `TWINT` và bit `TWSTO` bị giới hạn bởi `TWI_TIMEOUT_LOOPS = 2000U`. Nếu `SDA` hoặc `SCL` lỏng, hoặc LCD không gắn vào mạch, hàm gửi `STOP` rồi thoát an toàn và vòng lặp điều khiển động cơ không bị treo.

Mỗi lần ghi `PCF8574T` kiểm tra các mã trạng thái `TWI_START` = `0x08`, `TWI_REP_START` = `0x10`, `TWI_MT_SLA_ACK` = `0x18` và `TWI_MT_DATA_ACK` = `0x28`. Ánh xạ ngõ ra như sau: `P0` là `RS`, `P1` là `RW` luôn bằng 0 vì chỉ ghi, `P2` là `E`, `P3` là `BL` luôn bằng 1, và `P4`–`P7` là `D4`–`D7`. Chuỗi khởi tạo 4-bit bám datasheet `HD44780U` [7]. Firmware chờ 60 ms sau cấp nguồn, bật đèn nền, gửi nibble `0x03` ba lần với trễ 5 ms, 1 ms và 1 ms, rồi gửi `0x02` để vào chế độ 4-bit. Sau đó bốn lệnh `0x28`, `0x0C`, `0x06` và `0x01` chọn hai dòng ma trận 5×8, bật hiển thị tắt con trỏ, tự tăng con trỏ không dịch khung và xóa màn hình với trễ 2 ms.

Bản tin hiển thị có định dạng cố định 2 dòng × 16 ký tự để không còn ký tự cũ khi số chữ số thay đổi:

- **Dòng 0, địa chỉ DDRAM `0x80`:** `M:POT D:FWD 075%`. Chế độ là `POT` hoặc `BTN`, trạng thái là `FWD`, `REV`, `STP` hoặc `FLT` (ưu tiên `FLT` khi `state->fault = 1`), và `duty_pct` có ba chữ số đệm số 0.
- **Dòng 1, địa chỉ DDRAM `0xC0`:** `SPD: +0125 RPM  `. Dòng này hiển thị dấu `+` hoặc `-` cùng bốn chữ số tốc độ Encoder, kẹp cực đại ở 9999.

Để giảm tải cho bus I2C và tránh nhấp nháy, `lcd_i2c_update()` lưu hai bộ đệm tĩnh `prev0[16]` và `prev1[16]` theo cơ chế diff-skip. Nếu cả 32 ký tự không đổi so với khung trước, hàm trả về ngay mà không phát giao dịch I2C nào. Khi động cơ giữ tốc độ ổn định, thời gian CPU dành cho LCD vì vậy gần bằng không. Một lượt vẽ lại đầy đủ gồm 2 byte lệnh địa chỉ và 32 byte ký tự, tức 34 byte. Mỗi byte cần 4 lần gọi `pcf_write()` để tạo cạnh xuống của `E`, nên tổng cộng là 136 giao dịch I2C, khoảng 27 ms ở 100 kHz. Nếu lỗi truyền xảy ra giữa chừng, hàm thoát sớm mà không cập nhật `prev0`, `prev1`, và lần vẽ lại sau được thử ở chu kỳ 200 ms kế tiếp.

### 3.4.5 Mô-đun giao diện dòng lệnh UART CLI (`uart_cli.cpp`)

USART chạy ở 9600 bps, khung 8N1 [1]. Cấu hình gồm `UBRRH = 0` khi `URSEL = 0`, `UBRRL = 51`, `U2X = 0`, `UCSRB = (1 << RXEN) | (1 << TXEN)` và `UCSRC = (1 << URSEL) | (1 << UCSZ1) | (1 << UCSZ0)`. Theo (2.7) với $f_{\text{CPU}} = 8\text{ MHz}$, `UBRR = 51` cho tốc độ thực khoảng 9615 bps, lệch +0,16 % so với 9600 bps và nằm trong dung sai của truyền thông bất đồng bộ. Trên `ATmega8`, `UBRRH` và `UCSRC` dùng chung địa chỉ I/O nên phải phân biệt bằng bit `URSEL` [1].

Hàm `uart_poll_cmd()` nhận ký tự không chặn bằng cờ `RXC` và gom vào bộ đệm `s_line[UART_LINE_MAX]` dài 24 B, gồm tối đa 23 ký tự nội dung và một ký tự kết thúc chuỗi. Dòng quá dài dựng cờ `s_line_overflow` và bị hủy đến khi gặp ký tự xuống dòng, để không thực thi lệnh bị cắt cụt. Hàm `uart_parse_line()` bỏ khoảng trắng đầu dòng, không phân biệt chữ hoa thường và nhận tám lệnh ở Bảng 3.4.

*Bảng 3.4: Tập lệnh giao diện dòng lệnh UART CLI (9600 bps, 8N1, không phân biệt hoa/thường)*

| STT | Lệnh | Mã `UartCmdType` | Tham số | Hành vi thực thi trong `main.cpp` |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `F` | `CMD_FWD` | — | Không lỗi: đặt `pot_dir = DIR_FWD` (`MODE_POT`) hoặc `btn_target = +100` (`MODE_BTN`). Đang lỗi: in `IGNORED`. |
| 2 | `B` | `CMD_BACK` | — | Không lỗi: đặt `pot_dir = DIR_REV` (`MODE_POT`) hoặc `btn_target = -100` (`MODE_BTN`). Đang lỗi: in `IGNORED`. |
| 3 | `S` | `CMD_STOP` | — | Đặt `pot_dir = DIR_STOP`, `out = 0`, `btn_target = 0`, gọi `motor_drive(0)` ngay lập tức (không xóa cờ lỗi). |
| 4 | `M` | `CMD_TOGGLE_MODE` | — | Chuyển `MODE_POT` ↔ `MODE_BTN` bảo toàn giá trị `out` (bumpless transfer); in sự kiện `MODE POT` hoặc `MODE BTN`. |
| 5 | `V <n>` | `CMD_SET_SPEED` | `n` (-100..+100) | Không lỗi: tự chuyển sang `MODE_BTN`, kẹp `n` vào `[-100, 100]` và gán `btn_target = n`. Đang lỗi: in `IGNORED`. |
| 6 | `L` | `CMD_TOGGLE_LOG` | — | Đảo cờ `state.log_enabled` để bật hoặc tắt xuất log định kỳ 500 ms. |
| 7 | `C` | `CMD_CLEAR_FAULT` | — | Chỉ xóa `state.fault = 0` và in `FAULT CLEARED` khi chân `~FAULT` đã trở về mức logic cao. |
| 8 | `H` / `?` | `CMD_HELP` | — | In bảng hướng dẫn sử dụng lệnh đọc từ bộ nhớ Flash (`s_help` lưu bằng `PROGMEM`). |

Văn bản trợ giúp `s_help` dài 227 B và các nhãn của dòng log (`MODE=`, `DIR=`, `PWM=`, `RPM=`, `FLT=`, khoảng 50 B) nằm trong Flash bằng `PROGMEM`/`PSTR` và được đọc qua `pgm_read_byte()`. Cách này tiết kiệm gần 280 B SRAM trên tổng 1024 B. Bản tin log có dạng `MODE=POT DIR=STP PWM=0% RPM=0 FLT=0` và kết thúc bằng ký tự xuống dòng, thuận tiện cho theo dõi trên Serial Monitor và phân tích bằng script. Hàm `uart_tx_byte()` chờ cờ `UDRE` nên chiếm CPU trong lúc truyền, và ảnh hưởng của việc này lên định thời được phân tích ở mục 3.4.6.

### 3.4.6 Lập lịch tác vụ `millis()` và tổng hợp cấu hình hệ thống

Vòng `loop()` điều phối bốn tác vụ chu kỳ bằng phép so sánh không dấu `now - t_task >= PERIOD`. Mốc thời gian được cập nhật kiểu cộng dồn `t_task += PERIOD` thay vì `t_task = now`. Phép trừ không dấu xử lý đúng khi `millis()` 32-bit tràn sau khoảng 49,7 ngày. Cộng dồn mốc hạn chế sai số trôi pha giữa cửa sổ đo `ENCODER_SAMPLE_MS` và nhịp `RAMP_INTERVAL_MS`. Thời gian tăng tốc danh định từ 0 % lên 100 % cho bởi (3.5):

$$t_{\text{ramp}} = \frac{100}{\Delta D} \times T_{\text{ramp}} = \frac{100}{2} \times 50\text{ ms} = 2500\text{ ms} = 2,5\text{ s} \tag{3.5}$$

Bảng 3.5 tổng hợp chu kỳ các tác vụ và hằng số cấu hình chính trong `firmware/include/config.h`, cùng hằng số cục bộ `POT_DEADBAND_PCT`.

*Bảng 3.5: Định thời `millis()` và cấu hình firmware (`firmware/include/config.h`)*

| Nhóm cấu hình | Hằng số / Tác vụ | Giá trị | Đơn vị | Chức năng / Ảnh hưởng vận hành |
| :--- | :--- | :---: | :---: | :--- |
| Tác vụ định thời | `RAMP_INTERVAL_MS` (`t_ramp`) | 50 | ms | Đọc biến trở (EMA), cập nhật `out` theo `±RAMP_STEP_PCT` và gọi `motor_drive(out)` |
| Tác vụ định thời | `ENCODER_SAMPLE_MS` (`t_rpm`) | 200 | ms | Đọc nguyên tử `enc_ticks`, tính `state.rpm` nguyên (`int32_t`) |
| Tác vụ định thời | `LCD_REFRESH_MS` (`t_lcd`) | 200 | ms | Định dạng 2×16 ký tự và gửi qua I2C khi khung hình thay đổi (diff-skip) |
| Tác vụ định thời | `UART_LOG_INTERVAL_MS` (`t_log`) | 500 | ms | Xuất dòng log trạng thái khi `state.log_enabled = 1` |
| Tham số điều khiển | `RAMP_STEP_PCT` | 2 | % | Bước thay đổi PWM mỗi 50 ms (0–100 % trong 2,5 s) |
| Tham số điều khiển | `POT_SMOOTH_SHIFT` | 2 | — | Dịch bit lọc EMA, $\alpha = 1/4 = 0,25$ |
| Hằng số cục bộ | `POT_DEADBAND_PCT` (`motor_control.cpp`, dòng 5) | 2 | % | Vùng chết của chiết áp; không nằm trong `config.h` |
| Tham số nút nhấn | `BTN_DEBOUNCE_MS` | 30 | ms | Ngưỡng chống dội mức ổn định cho `Run_Forward`, `Stop`, `Run_Backward` |
| Tham số nút nhấn | `BTN_STOP_HOLD_MS` | 1500 | ms | Thời gian giữ nút `Stop` để đổi chế độ `MODE_POT` ↔ `MODE_BTN` |
| Tham số Encoder | `ENCODER_PPR` / `ENCODER_INVERT_DIR` | 330 / 0 | xung/vòng / — | Giá trị mặc định cần hiệu chỉnh theo động cơ thực; đảo dấu RPM khi đặt 1 |
| Thông số phần cứng | `F_CPU_HZ` / `LCD_I2C_ADDR` / `UART_BAUD` | 8 000 000 / `0x20` / 9600 | Hz / — / bps | Xung nhịp MCU, địa chỉ 7-bit `PCF8574T` và tốc độ truyền UART |

Các hằng số trong `config.h` nằm tập trung trong một tệp. Khi thay động cơ có số xung Encoder khác 330 xung/vòng, đảo cực kênh A/B hoặc đổi độ dốc tăng tốc `t_ramp`, người vận hành chỉ cần sửa `config.h` và biên dịch lại. Ngoại lệ duy nhất là `POT_DEADBAND_PCT`, nằm trong `motor_control.cpp`.

**Ghép định thời giữa log UART, LCD và giám sát `~FAULT`:** Hàm `uart_tx_byte()` chờ cờ `UDRE` nên chặn CPU trong lúc truyền. Ở 9600 bps mỗi ký tự mất khoảng 1,04 ms, nên một dòng log dài 37–43 B chiếm khoảng 39–45 ms. Khi nội dung thay đổi, `lcd_i2c_update()` tốn thêm khoảng 27 ms. Tại bội chung 1000 ms của chu kỳ 200 ms và 500 ms, hai việc có thể trùng nhau. Khi đó một vòng `loop()` bị chặn tối đa khoảng 66–72 ms và một nhịp ramp 50 ms bị trễ.

Trong thời gian bị chặn, `PD4` không được thăm dò. `DRV8872DDA` tự thử lại sau lỗi `OCP` với $t_{\text{RETRY}} \approx 3\text{ ms}$ [2], ngắn hơn nhiều so với 66–72 ms. Vì vậy thăm dò `PD4` trong `loop()` bắt chắc các lỗi kéo dài như `UVLO`, `TSD` hoặc kẹt trục liên tục, do nguyên nhân lỗi còn tồn tại khi vòng lặp quay lại. Tuy nhiên, một xung `OCP` thoáng qua cỡ 3 ms có thể bị bỏ sót nếu rơi đúng vào khung truyền UART hoặc vẽ LCD. Đây là hạn chế của phiên bản hiện tại. Người vận hành có thể tắt log bằng lệnh `L` khi cần ưu tiên đáp ứng, và hướng cải thiện là truyền UART theo ngắt hoặc chia nhỏ việc ghi UART và LCD qua nhiều vòng lặp.
