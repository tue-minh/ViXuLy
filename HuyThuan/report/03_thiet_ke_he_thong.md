# CHƯƠNG 3: THIẾT KẾ HỆ THỐNG PHẦN CỨNG VÀ PHẦN MỀM

Chương này trình bày quá trình thiết kế hoàn chỉnh hệ thống điều khiển và giám sát tốc độ động cơ DC chổi than trên hai phương diện phần cứng và phần mềm, đáp ứng trực tiếp các mục tiêu từ `MT1` đến `MT5` đã xác lập ở Chương 1. Phần phần cứng bao gồm kiến trúc tổng thể, bảng phân bổ 28 chân vi điều khiển `ATmega8L-8P`, thiết kế mạch nguyên lý sáu khối chức năng kèm tính toán linh kiện, và thông số bo mạch in (PCB) 2 lớp trên KiCad. Phần phần mềm mô tả kiến trúc mô-đun theo hướng trình điều khiển mức thanh ghi, vòng lặp không chặn (non-blocking loop), máy trạng thái chế độ hoạt động, xử lý ngoại vi và giao thức giám sát hai kênh LCD I2C – UART CLI.

## 3.1 Kiến trúc tổng thể và phân bổ chân vi điều khiển

Hệ thống được tổ chức theo kiến trúc phân khối rõ ràng nhằm cô lập đường dòng công suất động cơ với mạch logic nhạy nhiễu, đồng thời cho phép kiểm tra và hiệu chỉnh độc lập từng phân hệ. Toàn bộ bo mạch gồm sáu khối chức năng chính: khối nguồn và bảo vệ ngược cực, khối vi điều khiển trung tâm `ATmega8L-8P` (kèm mạch tạo xung nhịp, đặt lại và nạp chương trình trong mạch ISP), khối công suất cầu H `DRV8872DDA` kèm mạch bảo vệ lỗi `~FAULT` và đầu nối bộ mã hóa vòng quay (Encoder), khối giao diện ngõ vào/chỉ thị tại chỗ (ba nút nhấn, LED trạng thái, chiết áp điều tốc), khối hiển thị LCD 16×2 qua bộ mở rộng I2C `PCF8574T`, và khối giao tiếp nối tiếp UART phục vụ giám sát bằng giao diện dòng lệnh (UART CLI).

Trung tâm xử lý là vi điều khiển `ATmega8L-8P` (đóng gói PDIP-28, xung nhịp thạch anh ngoài 8 MHz), tiếp nhận ba nhóm tín hiệu đầu vào: lệnh vận hành từ ba nút nhấn tích cực cao (active-HIGH) hoặc qua UART, điện áp tương tự từ biến trở điều tốc đưa vào kênh `ADC0`, và chuỗi xung phản hồi tốc độ kèm tín hiệu chiều quay từ Encoder cùng cờ báo lỗi `~FAULT` mức tích cực thấp (active-LOW). Sau khi xử lý bằng thuật toán tăng/giảm tốc mượt (ramp) và kiểm tra điều kiện an toàn, vi điều khiển xuất hai kênh điều chế độ rộng xung (PWM) tần số 31,25 kHz (`OC1A` và `OC1B`) sang IC cầu H `DRV8872DDA` để điều khiển chiều quay và độ lớn điện áp trung bình cấp cho động cơ DC. Trạng thái vận hành thực tế gồm chế độ, chiều quay, chu kỳ nhiệm vụ PWM, tốc độ đo được (RPM) và cờ lỗi được cập nhật song song lên màn hình LCD 16×2 và cổng UART. Sơ đồ khối tổng thể hệ thống được trình bày ở Hình 3.1.

![Sơ đồ khối tổng thể hệ thống điều khiển và giám sát tốc độ động cơ DC](figures/fig_01_system_block.png)

*Hình 3.1: Sơ đồ khối tổng thể hệ thống.*

Từ Hình 3.1 có thể nhận thấy hệ thống vận hành theo cấu trúc điều khiển vòng hở có giám sát tốc độ: biến trở hoặc nút nhấn/UART quyết định chu kỳ nhiệm vụ PWM đặt, còn Encoder chỉ đóng vai trò phản hồi hiển thị tốc độ thực tế mà chưa nối vào vòng hồi tiếp điều chỉnh PWM tự động. Cách phân tách này giúp phần cứng gọn nhẹ, giảm rủi ro mất ổn định khi thử nghiệm tầng công suất lần đầu, đồng thời giữ sẵn đường tín hiệu `INT0`, `INT1` để nâng cấp lên điều khiển vòng kín PID ở các phiên bản sau.

Để khai thác đầy đủ ngoại vi phần cứng của `ATmega8L-8P` mà không phải dùng bộ ghép kênh ngoài, 28 chân của gói PDIP-28 được ánh xạ cố định theo mạng dây (netlist) thực tế trên sơ đồ nguyên lý KiCad. Tiêu chí phân bổ ưu tiên giữ nguyên các chân chức năng chuyên dụng của vi điều khiển (`OC1A`/`OC1B` cho PWM, `INT0`/`INT1` cho Encoder, `ADC0` cho biến trở, `PC4`/`PC5` cho TWI/I2C, `PD0`/`PD1` cho USART và `PB3`–`PB5` cho nạp ISP), đồng thời gom ba nút nhấn và chân `~FAULT` về cùng cổng `PORTD` để đơn giản hóa thao tác quét thanh ghi `PIND` bằng mặt nạ bit. Chi tiết phân bổ toàn bộ 28 chân của `U1` (`ATmega8L-8P`) được liệt kê trong Bảng 3.1.

*Bảng 3.1: Phân bổ toàn bộ 28 chân vi điều khiển `U1` (`ATmega8L-8P`, PDIP-28)*

| Số chân | Tên chân MCU | Nhãn mạng PCB | Chức năng trong hệ thống | Ghi chú kéo lên / kéo xuống ngoài & kết nối |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `PC6/~RESET` | `NRST` | Đặt lại cứng và điều khiển khi nạp ISP | Kéo lên `R4` (10 kΩ), nút `NRST_SW1`, tụ lọc `C9` (< 10 nF), nối `J5` |
| 2 | `PD0/RXD` | `RX_MCU` | Nhận dữ liệu UART từ máy tính/USB-UART | Nối chân 3 của đầu nối `J3` (1×3) |
| 3 | `PD1/TXD` | `TX_MCU` | Phát dữ liệu UART (log và phản hồi CLI) | Nối chân 2 của đầu nối `J3` (1×3) |
| 4 | `PD2/INT0` | `INT0` | Ngõ vào Encoder kênh A (ngắt cạnh lên) | Kéo lên ngoài `R7` (4,7 kΩ), nối chân 4 của `J1` |
| 5 | `PD3/INT1` | `INT1` | Ngõ vào Encoder kênh B (xác định chiều) | Kéo lên ngoài `R8` (4,7 kΩ), nối chân 5 của `J1`; firmware chỉ đọc mức GPIO |
| 6 | `PD4/XCK/T0` | `~FAULT` | Tín hiệu báo lỗi từ `DRV8872DDA` (active-LOW) | Kéo lên ngoài `R6` (10 kΩ); không bật pull-up nội |
| 7 | `VCC` | `+5V` | Nguồn cấp logic dương +5 V | Tụ khử nhiễu (decoupling) 100 nF đặt sát chân IC |
| 8 | `GND` | `GND` | Điểm tham chiếu đất chung | Nối mặt phẳng đất trên PCB |
| 9 | `PB6/XTAL1/TOSC1` | `XTAL1` | Ngõ vào dao động thạch anh 8 MHz | Nối thạch anh `Y1` và tụ tải `C1` (22 pF) xuống `GND` |
| 10 | `PB7/XTAL2/TOSC2` | `XTAL2` | Ngõ ra dao động thạch anh 8 MHz | Nối thạch anh `Y1` và tụ tải `C2` (22 pF) xuống `GND` |
| 11 | `PD5/T1` | `Run_Backward1` | Nút nhấn quay lùi (`BTN_BACK_PIN`, active-HIGH) | Kéo xuống ngoài qua mảng điện trở `RN1` (1 kΩ); `INPUT` không pull-up nội |
| 12 | `PD6/AIN0` | `Stop1` | Nút nhấn dừng / giữ đổi chế độ (`BTN_STOP_PIN`) | Kéo xuống ngoài qua mảng điện trở `RN1` (1 kΩ); `INPUT` không pull-up nội |
| 13 | `PD7/AIN1` | `Run_Forward1` | Nút nhấn quay tới (`BTN_FWD_PIN`, active-HIGH) | Kéo xuống ngoài qua mảng điện trở `RN1` (1 kΩ); `INPUT` không pull-up nội |
| 14 | `PB0/ICP1` | — | Không sử dụng (`NC`) | Để hở trên mạch in |
| 15 | `PB1/OC1A` | `TIM1_A` | Ngõ ra PWM điều khiển chân `IN1` của `U4` | Tạo PWM kênh thuận bởi `Timer1` (31,25 kHz) |
| 16 | `PB2/SS/OC1B` | `TIM1_B` | Ngõ ra PWM điều khiển chân `IN2` của `U4` | Tạo PWM kênh nghịch bởi `Timer1` (31,25 kHz) |
| 17 | `PB3/MOSI/OC2` | `MOSI` | Đường dữ liệu vào nối tiếp khi nạp ISP | Nối đầu nối nạp `J5` |
| 18 | `PB4/MISO` | `MISO` | Đường dữ liệu ra nối tiếp khi nạp ISP | Nối đầu nối nạp `J5` |
| 19 | `PB5/SCK` | `SCK` | Đường xung nhịp đồng bộ khi nạp ISP | Nối đầu nối nạp `J5` |
| 20 | `AVCC` | `+5V` | Nguồn cấp cho khối tương tự và ADC | Nối trực tiếp `+5V` kèm tụ khử nhiễu 100 nF |
| 21 | `AREF` | `Net-(U1-AREF)` | Chân điện áp tham chiếu ngoài của ADC | `[cần xác minh: linh kiện nối trên net Net-(U1-AREF)]`; firmware chọn tham chiếu nội `AVCC` |
| 22 | `GND` | `GND` | Đất khối tương tự | Nối `GND` chung trên PCB |
| 23 | `PC0/ADC0` | `ADC0` | Đọc điện áp tương tự từ biến trở `RV1` (10 kΩ) | Tụ lọc nhiễu RC `C6` (100 nF) xuống `GND` |
| 24 | `PC1/ADC1` | — | Không sử dụng (`NC`) | Để hở trên mạch in |
| 25 | `PC2/ADC2` | — | Không sử dụng (`NC`) | Để hở trên mạch in |
| 26 | `PC3/ADC3` | — | Không sử dụng (`NC`) | Để hở trên mạch in |
| 27 | `PC4/ADC4/SDA` | `SDA` | Đường dữ liệu bus TWI/I2C tới `U3` (`PCF8574T`) | Kéo lên `+5V` qua `R3` hoặc `R5` (4,7 kΩ) |
| 28 | `PC5/ADC5/SCL` | `SCL` | Đường xung nhịp bus TWI/I2C tới `U3` (`PCF8574T`) | Kéo lên `+5V` qua `R5` hoặc `R3` (4,7 kΩ) |

Trong Bảng 3.1 có bốn chân hoàn toàn bỏ trống (`PB0`, `PC1`, `PC2`, `PC3`), tạo dư địa thuận lợi nếu cần bổ sung cảm biến dòng tương tự, cảm biến nhiệt độ hoặc ngõ vào giới hạn hành trình ở giai đoạn mở rộng. Đáng chú ý, việc cấu hình `PD2`, `PD3`, `PD4`, `PD5`, `PD6`, `PD7` đều không bật điện trở kéo lên nội của `ATmega8L-8P` đảm bảo trạng thái logic xác định hoàn toàn do mạng điện trở ngoài quyết định, tránh xung đột mức áp khi các nút nhấn hoặc ngõ ra hở máng (open-drain) giao tiếp với mạch logic 5 V.

## 3.2 Thiết kế mạch nguyên lý từng khối

Sơ đồ nguyên lý tổng thể của hệ thống được xây dựng trên phần mềm KiCad (`hardware/hardware.kicad_sch`). Khung chèn hình xuất từ tệp thiết kế gốc được đặt tại Hình 3.2; tổng hợp linh kiện chính của sáu khối chức năng được tóm tắt tại Bảng 3.2, còn chi tiết từng khối bám sát kết nối mạng đã kiểm chứng trong dự án.

> **[VỊ TRÍ CHÈN ẢNH — Hình 3.2]**
>
> **Nội dung cần chèn:** Ảnh xuất toàn trang sơ đồ nguyên lý mạch tổng thể từ KiCad (`hardware/hardware.kicad_sch`), độ phân giải tối thiểu 300 DPI, nền trắng, rõ ký hiệu linh kiện và tên nhãn mạng (`NRST`, `TIM1_A`, `TIM1_B`, `~FAULT`, `INT0`, `INT1`, `SDA`, `SCL`, `ADC0`, `RX_MCU`, `TX_MCU`).

*Hình 3.2: Sơ đồ nguyên lý mạch tổng thể thiết kế trên KiCad.*

### 3.2.1 Khối nguồn và bảo vệ ngược cực

Khối nguồn tiếp nhận điện áp một chiều từ đầu nối `J4`, đi qua diode Schottky `D5` (`SS34`, định mức 40 V, 3,0 A) nhằm bảo vệ mạch khỏi nguy cơ đấu ngược cực nguồn [9], [10]. So với diode chỉnh lưu silic thông thường ($V_F$ khoảng 0,7–1,0 V), diode Schottky có điện áp rơi thuận nhỏ hơn ($V_F \le 0,50\text{–}0,55\text{ V}$ tại $I_F = 3,0\text{ A}$, $T_J = 25\,^\circ\text{C}$), giúp giảm tổn hao công suất và hạn chế sụt áp trước tầng ổn áp [9], [10]. Lưu ý về mặt cơ khí linh kiện, dấu chân (footprint) trên tệp `hardware/hardware.kicad_pcb` là `Diode_SMD:D_SMA` (DO-214AC), khớp với các dòng thương mại như `SS34`/`SX34` đóng gói SMA [10], trong khi tài liệu gốc Vishay (`88751`) dùng gói SMC (DO-214AB) [9]; do đó cần kiểm tra đúng mã hãng trước khi hàn lắp hàng loạt `[cần xác minh: hãng sản xuất thực tế của diode SS34 lắp trên mạch để khớp footprint D_SMA]`.

Nhánh nguồn động cơ được lọc bằng tụ hóa dung lượng lớn `C12` (100 µF, kiểu `CP_Elec_6.3x5.9`) để hấp thụ xung dòng đóng cắt tức thời của cầu H và hạn chế sụt áp trên đường `VCC`. Nhánh nguồn logic +5 V sử dụng IC ổn áp tuyến tính cố định `U2` (`LM7805`, kiểu vỏ TO-220) [5], [6]. Trên sơ đồ nguyên lý `hardware/hardware.kicad_sch`, cặp tụ `C5` và `C7` (10 µF, gói `C_0603`) đều được đánh dấu **DNP** (`dnp yes`, `in_bom no`, `on_board no`) nên **không lắp thực tế trên PCB**. Do đó, nhánh ổn áp hiện chỉ dựa vào tụ hóa lọc nguồn tổng `C12` (100 µF) và năm tụ gốm khử nhiễu cao tần 100 nF (`C3`, `C4`, `C8`, `C10`, `C11`) đặt phân tán sát chân cấp nguồn của các IC (`U1`, `U3`, `U4`, và nhánh `+5V`/`AVCC`). Datasheet `LM7805` khuyến nghị tụ $C_{\text{IN}} \ge 0,33\text{ µF}$ và $C_O \approx 0,1\text{ µF}$ đặt sát chân IC để đảm bảo ổn định vòng phản hồi [5], [6]; vì vậy cần kiểm tra kỹ độ gợn áp và tính ổn định ngõ ra +5 V trong kịch bản thử nghiệm cấp nguồn `TC01` (Chương 4). Trạng thái có nguồn +5 V được chỉ thị trực quan bằng đèn LED `D1` mắc nối tiếp điện trở hạn dòng 1 kΩ nằm trong mảng điện trở `RN1`.

### 3.2.2 Khối vi điều khiển trung tâm và mạch nạp ISP

Khối vi điều khiển gồm `U1` (`ATmega8L-8P`, gói PDIP-28) hoạt động ở điện áp +5 V với dao động thạch anh ngoài `Y1` (8 MHz) nối vào hai chân `PB6/XTAL1` và `PB7/XTAL2`. Hai tụ tải `C1` và `C2` (22 pF) nối từ mỗi chân thạch anh xuống `GND` để tạo điều kiện cộng hưởng ổn định cho mạch dao động Pierce bên trong chip [1]. Việc chọn thạch anh ngoài 8 MHz thay vì bộ dao động RC nội giúp sai số tần số chỉ ở mức vài chục ppm, đảm bảo độ chính xác của tốc độ baud UART (9600 bps), tần số PWM (31,25 kHz), tần số TWI (100 kHz) và cửa sổ đo tốc độ Encoder (200 ms).

Mạch đặt lại (Reset) dùng nút nhấn `NRST_SW1` nối chân `NRST` xuống `GND`, kết hợp điện trở kéo lên `R4` (10 kΩ) lên `+5V` và tụ `C9` (< 10 nF) lọc nhiễu thoáng qua `[cần xác minh: giá trị điện dung cụ thể của C9 trên schematic]`. Việc giữ điện dung `C9` dưới 10 nF rất quan trọng vì nếu tụ đặt lại quá lớn, mạch nạp lập trình trong mạch (ISP) khó kéo nhanh chân `~RESET` xuống mức thấp khi đồng bộ giao thức SPI. Quá trình nạp firmware thực hiện qua đầu nối ISP `J5` (kết nối `MOSI`, `MISO`, `SCK`, `NRST`, `+5V`, `GND`) kết hợp jumper `JP2` phục vụ tùy chọn cách ly hoặc cấp nguồn khi nạp `[cần xác minh: cấu hình kết nối cụ thể của jumper JP2 và thứ tự chân trên J5]`.

### 3.2.3 Khối công suất cầu H `DRV8872DDA` và mạch giao tiếp Encoder

Tầng công suất động cơ dựa trên IC cầu H đơn `U4` (`DRV8872DDA`, gói `HTSOP-8-1EP` có pad tản nhiệt đáy PowerPAD) [2]. IC hỗ trợ dải điện áp cấp động cơ $V_M$ từ 6,5 V đến 45 V, dòng đỉnh 3,6 A và tần số PWM lên tới 100 kHz, phù hợp với tần số điều khiển 31,25 kHz của firmware [2]. Hai chân điều khiển `IN1` và `IN2` của `U4` được nối lần lượt với `PB1/OC1A` (`TIM1_A`) và `PB2/OC1B` (`TIM1_B`); do bên trong `DRV8872DDA` đã tích hợp sẵn điện trở kéo xuống cho `IN1` và `IN2` [2], cầu H luôn giữ ở trạng thái thả trôi an toàn (coast) khi vi điều khiển đang reset hoặc các chân ở trạng thái trở kháng cao (Hi-Z).

Chân báo lỗi `~FAULT` (hay `nFAULT`) của `U4` có cấu trúc ngõ ra cực máng hở (open-drain), chỉ kéo xuống mức thấp khi xuất hiện sự cố khóa bảo vệ sụt áp (`UVLO`), quá dòng (`OCP`) hoặc quá nhiệt (`TSD`) [2]. Vì vậy mạch bắt buộc bố trí điện trở kéo lên ngoài `R6` (10 kΩ) nối giữa đường `~FAULT` và `+5V` trước khi đưa vào chân `PD4` của `ATmega8L-8P`. Toàn bộ kết nối ra động cơ và bộ mã hóa vòng quay được gom về một đầu nối chung `J1` (6 chân): chân 1 (`M1`), chân 2 (`M2`) nối từ hai ngõ ra công suất `OUT1`/`OUT2` của `U4`; chân 3 (`GND`) và chân 6 (`+5V`) cấp nguồn cho cảm biến Encoder; chân 4 (`INT0`) và chân 5 (`INT1`) nhận xung pha A và pha B. Hai điện trở kéo lên ngoài `R7` và `R8` (4,7 kΩ) được đặt trên đường `INT0` và `INT1` nhằm tương thích với cả Encoder ngõ ra cực thu hở (open-collector) lẫn push-pull.

### 3.2.4 Khối nút nhấn, LED chỉ thị và biến trở điều tốc

Giao diện điều khiển tại chỗ gồm ba nút nhấn `Run_Forward1`, `Stop1` và `Run_Backward1` được mắc theo kiểu tích cực cao (active-HIGH): khi nhấn sẽ đóng điện áp +5 V vào lần lượt các chân `PD7`, `PD6` và `PD5`. Ở trạng thái nhả nút, ba đường tín hiệu được giữ chắc ở mức logic 0 thông qua mảng điện trở kéo xuống `RN1` (1 kΩ). Giá trị 1 kΩ tương ứng dòng tải khoảng 5 mA mỗi nút khi nhấn giữ ở +5 V, giúp tăng khả năng chống nhiễu cảm ứng từ đường động cơ `M1`/`M2` tốt hơn so với điện trở kéo xuống quá lớn. Tuy nhiên, cần kiểm tra cụ thể sơ đồ nối chân của mảng `RN1` vì thành phần này cũng kiêm nhiệm điện trở hạn dòng cho LED nguồn `D1` `[cần xác minh: kiểu đóng gói, sơ đồ chân nội bộ và công suất chịu tải của mảng điện trở RN1 và RN2]`.

Ba LED trạng thái `D4`, `D3`, `D2` được nối qua mảng điện trở hạn dòng `RN2` (4,7 kΩ) nhằm chỉ thị trực quan các kênh thao tác/trạng thái trên bo mạch `[cần xác minh: ánh xạ chính xác từng LED D2, D3, D4 với từng nút nhấn hoặc tín hiệu logic trên sơ đồ nguyên lý]`. Với nguồn 5 V và điện áp thuận LED thông thường khoảng 1,8–2,2 V, điện trở 4,7 kΩ giới hạn dòng qua mỗi LED ở mức xấp xỉ 0,6–0,7 mA, đủ nhận biết trong môi trường trong nhà và tiết kiệm dòng tiêu thụ cho IC ổn áp `LM7805`. Đối với điều tốc tương tự, chiết áp `RV1` (10 kΩ) hoạt động như cầu phân áp giữa `+5V` và `GND`, đưa điện áp đầu ra vào `PC0/ADC0`; tụ gốm `C6` (100 nF) mắc song song từ ngõ vào `ADC0` xuống `GND` để tạo bộ lọc thông thấp thụ động RC cắt nhiễu cao tần trước khi lấy mẫu ADC (tần số cắt lớn nhất tại vị trí giữa chiết áp có $R_{\text{th}} = 2,5\text{ k}\Omega$ là $f_c = \frac{1}{2\pi \cdot 2500 \cdot 10^{-7}} \approx 637\text{ Hz}$).

### 3.2.5 Khối hiển thị LCD 16×2 giao tiếp I2C

Để chỉ tốn hai chân vi điều khiển (`PC4/SDA`, `PC5/SCL`) thay vì sáu đến bảy chân giao tiếp song song, màn hình tinh thể lỏng `DS1` (`WC1602A`, 16×2 ký tự, tương thích bộ điều khiển `HD44780U`/`ST7066U` [7], [8]) được điều khiển gián tiếp thông qua IC mở rộng ngõ ra 8-bit `U3` (`PCF8574T`, kiểu vỏ SOIC-16W) [3], [4]. Ba chân chọn địa chỉ `A0`, `A1`, `A2` của `PCF8574T` được nối đất (`GND`), cố định địa chỉ I2C 7-bit là `0x20` (khung ghi 8-bit `0x40`) [3]. Hai điện trở kéo lên ngoài `R3` và `R5` (4,7 kΩ) được đặt trên đường `SDA` và `SCL` để đảm bảo mức logic cao cho bus cực máng hở I2C.

Độ tương phản chữ trên `DS1` được chỉnh cơ học bằng biến trở tinh chỉnh `RV2` (10 kΩ) cấp điện áp vào chân `VO` của LCD. Mạch đèn nền LCD (LED backlight) sử dụng transistor NPN `Q1` (`SS8050`, đóng gói SOT-23 [11]) hoạt động như khóa đóng cắt phía thấp (low-side switch), được kích cực nền trực tiếp từ chân `P3` (`BL`) của `PCF8574T` kết hợp điện trở kéo lên `R2` (4,7 kΩ) nối từ `P3` lên `+5V` để đảm bảo dòng phân cực khi ngõ ra ở mức cao. Nguồn cấp cho cực dương đèn nền đi qua cầu nối chọn `JP1` và điện trở hạn dòng `R1` (100 Ω). Cách dùng `Q1` rời giúp tách dòng đèn nền (thường vài chục mA) khỏi khả năng chịu dòng của ngõ ra chuẩn bán song hướng (quasi-bidirectional) trên `PCF8574T` (giới hạn kéo xuống tối đa 25 mA/chân, tổng 80 mA toàn chip [3]), đảm bảo IC mở rộng luôn làm việc trong vùng an toàn.

### 3.2.6 Khối giao tiếp UART

Khối giao tiếp nối tiếp được đưa ra đầu nối 3 chân `J3` (1×3) với thứ tự lần lượt: chân 1 (`GND`), chân 2 (`TX_MCU` nối `PD1/TXD`) và chân 3 (`RX_MCU` nối `PD0/RXD`). Việc bố trí chân nối trực tiếp theo mức logic TTL 5 V cho phép cắm nhanh mạch chuyển đổi USB-UART rời (như CH340, CP2102 hoặc FT232) trong quá trình kiểm thử và giám sát trên máy tính mà không phải tích hợp thêm IC giao tiếp USB trên bo mạch, đồng thời giảm diện tích PCB và tránh nhiễu xung nhịp USB. Khi kết nối, người vận hành cần đấu chéo `TX_MCU` vào `RX` và `RX_MCU` vào `TX` của bộ chuyển đổi, đồng thời nối chung `GND`.

*Bảng 3.2: Tóm tắt các khối mạch nguyên lý và linh kiện chính (BOM chi tiết 44 linh kiện tham chiếu Phụ lục A, Bảng A.1)*

| STT | Khối chức năng | Ký hiệu & linh kiện chính | Giá trị / Mã linh kiện | Vai trò kỹ thuật |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Nguồn & bảo vệ ngược cực | `J4`, `D5`, `U2`, `C5`, `C7`, `C12`, `C3`/`C4`/`C8`/`C10`/`C11`, `D1` | `SS34`, `LM7805`, `C5`/`C7` 10 µF (DNP, không lắp), `C12` 100 µF, 100 nF, LED + `RN1` (1 kΩ) | Chống ngược cực, ổn áp +5 V, lọc nguồn động cơ và khử nhiễu cao tần |
| 2 | Vi điều khiển & nạp ISP | `U1`, `Y1`, `C1`, `C2`, `NRST_SW1`, `R4`, `C9`, `J5`, `JP2` | `ATmega8L-8P`, 8 MHz, 22 pF, 10 kΩ, < 10 nF | Xử lý trung tâm, tạo xung nhịp chính xác, đặt lại và nạp chương trình ISP |
| 3 | Cầu H & giao tiếp Encoder | `U4`, `R6`, `J1` (6 chân), `R7`, `R8` | `DRV8872DDA`, 10 kΩ, 4,7 kΩ | Lái động cơ DC, kéo lên `~FAULT`, đấu nối `M1`/`M2` và kéo lên xung Encoder |
| 4 | Nút nhấn, LED & biến trở | `Run_Forward1`, `Stop1`, `Run_Backward1`, `RN1`, `D2`–`D4`, `RN2`, `RV1`, `C6` | `RN1` (1 kΩ), `RN2` (4,7 kΩ), 10 kΩ, 100 nF | Điều khiển tại chỗ active-HIGH, chỉ thị trạng thái và đặt tốc độ tương tự lọc RC |
| 5 | Hiển thị LCD I2C | `U3`, `R3`, `R5`, `DS1`, `RV2`, `JP1`, `R1`, `Q1`, `R2` | `PCF8574T` (`0x20`), 4,7 kΩ, `WC1602A`, 10 kΩ, 100 Ω, `SS8050` | Giao tiếp I2C điều khiển LCD 4-bit, chỉnh tương phản và đóng cắt đèn nền |
| 6 | Giao tiếp UART | `J3` (1×3) | `1:GND`, `2:TX_MCU`, `3:RX_MCU` | Kết nối bộ chuyển đổi USB-UART ngoài phục vụ CLI và ghi log |

### 3.2.7 Tính toán và kiểm chứng giá trị linh kiện chủ chốt

Một số linh kiện thụ động và bán dẫn trong mạch cần được kiểm chứng bằng công thức tiêu chuẩn từ datasheet để làm rõ điều kiện hoạt động an toàn.

**Kiểm tra điện trở kéo lên bus I2C (`R3`, `R5` = 4,7 kΩ):** Theo đặc tả bus I2C Standard-mode (100 kHz) của NXP (`UM10204` Rev. 7.0) [12], biên dưới và biên trên của điện trở kéo lên $R_p$ xác định theo công thức (3.1):

$$R_{p(\min)} = \frac{V_{DD(\max)} - V_{OL(\max)}}{I_{OL(\min)}}, \qquad R_{p(\max)} = \frac{t_{r(\max)}}{0,8473 \times C_b} \tag{3.1}$$

trong đó $V_{DD(\max)} = 5,0\text{ V}$ là điện áp nguồn logic (chưa tính dung sai ổn áp), $V_{OL(\max)} = 0,4\text{ V}$ là điện áp ngõ ra mức thấp cực đại, $I_{OL(\min)} = 3\text{ mA}$ là dòng kéo xuống tối thiểu, $t_{r(\max)} = 1000\text{ ns}$ là thời gian sườn lên cực đại ở chế độ 100 kHz, và $C_b$ (pF) là điện dung tổng ký sinh trên mỗi đường `SDA`/`SCL` [12]. Thay số vào (3.1) thu được $R_{p(\min)} = (5,0 - 0,4)/0,003 \approx 1,53\text{ k}\Omega$. Ở chiều ngược lại, nếu xét biên xấu nhất $C_{b(\max)} = 400\text{ pF}$ thì $R_{p(\max)} \approx 2,95\text{ k}\Omega$, nhỏ hơn giá trị 4,7 kΩ đang dùng trên mạch. Tuy nhiên, giải ngược bất phương trình $R_{p(\max)} \ge 4,7\text{ k}\Omega$ từ (3.1) cho điều kiện (3.2):

$$C_b \le \frac{1000 \times 10^{-9}}{0,8473 \times 4700} \approx 251\text{ pF} \tag{3.2}$$

Do bo mạch chỉ chứa duy nhất một thiết bị `target` (`slave`) là `PCF8574T` nằm gần `ATmega8L-8P` trên đường mạch ngắn của PCB kích thước 85,00 mm × 85,68 mm, điện dung thực tế $C_b$ thường nhỏ hơn 100 pF (ứng với $R_{p(\max)} \approx 11,8\text{ k}\Omega$). Vì vậy giá trị $R_3 = R_5 = 4,7\text{ k}\Omega$ thỏa mãn chuẩn I2C 100 kHz với điều kiện (3.2) được giữ vững (không mắc thêm cáp dài hay nhiều thiết bị song song làm $C_b$ vượt 250 pF).

**Tính toán điện trở hạn dòng đèn nền LCD (`R1` = 100 Ω):** Khi `PCF8574T` xuất mức cao tại `P3` (`BL`), transistor `Q1` (`SS8050`) dẫn bão hòa với điện áp rơi bão hòa $V_{CE(\text{sat})} \le 0,5\text{ V}$ (tại $I_C = 500\text{ mA}$, $I_B = 50\text{ mA}$; thực tế nhỏ hơn nhiều ở dòng vài chục mA) [11]. Dòng điện qua đèn nền LED xấp xỉ theo công thức (3.3):

$$I_{\text{BL}} = \frac{V_{DD} - V_{F,\text{BL}} - V_{CE(\text{sat})}}{R_1} \tag{3.3}$$

trong đó $V_{DD} = 5,0\text{ V}$, $R_1 = 100\text{ }\Omega$, và $V_{F,\text{BL}}$ là điện áp thuận của cụm LED nền màn hình `WC1602A`. Do chưa có datasheet chính thức của đúng mã `WC1602A` `[cần xác minh: điện áp thuận Vf và dòng định mức đèn nền WC1602A]`, báo cáo chưa thay số chốt $I_{\text{BL}}$ trong (3.3). Về mặt an toàn đóng cắt, transistor `SS8050` chịu dòng cực góp $I_C = 1,5\text{ A}$ và công suất $P_C = 300\text{ mW}$ [11], dư biên an toàn lớn cho mọi đèn nền LCD 16×2 tiêu chuẩn (vốn tiêu thụ vài chục mA).

**Đánh giá tổn hao nhiệt trên `LM7805` (`U2`) và diode `SS34` (`D5`):** Công suất tiêu tán trên IC ổn áp tuyến tính và diode bảo vệ ngược cực được tính lần lượt theo công thức (3.4):

$$P_d = (V_{\text{in}} - V_{\text{out}}) \times I_{\text{load}}, \qquad P_D = V_F \times I_{\text{motor,tb}} \tag{3.4}$$

trong đó $V_{\text{out}} = 5,0\text{ V}$ (dải 4,8–5,2 V tại $T_J = 25\,^\circ\text{C}$), điện áp rơi tối thiểu (dropout voltage) điển hình là 2,0 V tại 1,0 A [5], [6], $V_F \le 0,50\text{–}0,55\text{ V}$ [9], [10], $I_{\text{load}}$ (A) là dòng tải nhánh logic +5 V đi qua `LM7805`, và $I_{\text{motor,tb}}$ (A) là dòng điện trung bình đi qua diode `D5` (bao gồm cả dòng cấp tầng động cơ). Để `LM7805` duy trì ổn áp đúng 5 V, điện áp ngõ vào sau `D5` phải đạt tối thiểu 7,0 V (tương ứng nguồn cấp tại `J4` không thấp hơn khoảng 7,5 V ở tải danh định và không vượt quá 35 V — giới hạn $V_{\text{IN}(\max)}$ của `LM7805` [5], [6]). Lưu ý thêm dòng ra cực đại được TI công bố là 1,5 A (với tản nhiệt đủ) [5] trong khi onsemi đảm bảo tối thiểu 1,0 A [6], nên khi tính thiết kế cần giới hạn biên an toàn dưới 1,0 A. Việc đánh giá định lượng tổn hao $P_d$ theo (3.4) và nhu cầu gắn tản nhiệt nhôm rời cho `U2` hiện đang chờ thông số nguồn thực tế `[cần số liệu: điện áp cấp đầu vào V_in (V) và dòng tải cực đại nhánh +5 V I_load (A)]`.

## 3.3 Thiết kế mạch in PCB

Từ sơ đồ nguyên lý đã hoàn thiện, mạch in hai lớp (`F.Cu` và `B.Cu`) được thiết kế và xuất bản trên KiCad tại tệp `hardware/hardware.kicad_pcb`. Thông số vật lý đã kiểm chứng trực tiếp từ tệp thiết kế gồm: kích thước bo mạch **85,00 mm × 85,68 mm**, tổng cộng **44 dấu chân linh kiện (footprints)**, **415 đoạn mạch (tracks)** và **64 lỗ xuyên liên kết lớp (vias)**. Toàn bộ dữ liệu sản xuất (Gerber và tệp khoan lỗ NC Drill) đã được đóng gói sẵn sàng đặt gia công tại `hardware/HuyThuan_Gerber/HuyThuan.zip`. Các thông số chưa trích xuất trực tiếp từ báo cáo KiCad gồm độ rộng cụ thể của đường công suất/tín hiệu, độ dày lớp đồng `[cần số liệu: độ rộng đường mạch công suất/tín hiệu (mm), độ dày đồng (oz)]` và kết quả chạy kiểm tra quy tắc điện/thiết kế `[cần số liệu: kết quả ERC và DRC trên KiCad (số lỗi, số cảnh báo)]`.

Quá trình bố trí linh kiện và đi dây tuân thủ bốn nguyên tắc kỹ thuật nhằm giảm nhiễu điện từ và đảm bảo tản nhiệt cho tầng công suất:

- **Tách biệt vùng công suất và vùng tín hiệu nhạy:** Các đường dòng lớn và sườn chuyển mạch nhanh (`M1`, `M2`, đường nguồn chính `VCC` và tụ lọc `C12`) được gom về gần đầu nối `J1` và `J4` ở biên bo mạch, cách xa vùng thạch anh `Y1`, đường tương tự `ADC0` từ biến trở `RV1`, bus I2C (`SDA`/`SCL`) và cặp dây xung Encoder (`INT0`/`INT1`). Việc bố trí ngắn đường dẫn `TIM1_A` và `TIM1_B` từ `U1` tới `U4` hạn chế phát xạ nhiễu ở tần số sóng mang 31,25 kHz.
- **Tản nhiệt cho IC cầu H `DRV8872DDA`:** Do sử dụng gói dán bề mặt `HTSOP-8-1EP` có pad nhiệt PowerPAD ở mặt đáy, vùng đồng dưới chân `U4` được nối xuống lớp đất rộng kết hợp các lỗ xuyên nhiệt (thermal vias) nhằm dẫn nhiệt nhanh sang mặt đồng đối diện [2]. Giải pháp này giúp giảm nhiệt trở tiếp giáp–môi trường ($R_{\theta JA}$), hạn chế nguy cơ kích hoạt nhầm bảo vệ quá nhiệt `TSD` khi động cơ làm việc gần dòng định mức.
- **Đặt tụ khử nhiễu sát chân cấp nguồn:** Các tụ gốm 100 nF (`C3`, `C4`, `C8`, `C10`, `C11`) cùng cặp tụ 22 pF (`C1`, `C2`) được đặt gần sát các chân nguồn và chân thạch anh của `U1`, `U3`, `U4` nhằm thu hẹp diện tích vòng dòng cao tần, giảm cảm ký sinh và giữ phẳng điện áp tham chiếu `AVCC` cho bộ chuyển đổi ADC.
- **Thuận tiện thao tác và đấu nối:** Ba nút nhấn điều khiển (`Run_Forward1`, `Stop1`, `Run_Backward1`), LED trạng thái (`D1`–`D4`), chiết áp `RV1`, đầu nối UART `J3` và đầu nối nạp ISP `J5` được sắp xếp hướng ra các cạnh bo mạch hoặc vùng thoáng phía trước để không bị vướng dây động cơ và dễ quan sát màn hình LCD `DS1` khi thử nghiệm.

Bản vẽ bố trí mạch in 2D hai lớp và mô hình 3D hoàn thiện của bo mạch được chèn tại khung Hình 3.3 và Hình 3.4.

> **[VỊ TRÍ CHÈN ẢNH — Hình 3.3]**
>
> **Nội dung cần chèn:** Ảnh chụp bố trí mạch in PCB 2D từ KiCad PCB Editor (`hardware/hardware.kicad_pcb`), hiển thị đồng thời cả hai lớp `F.Cu` và `B.Cu`, đường bao bo mạch 85,00 mm × 85,68 mm, vùng tản nhiệt có thermal vias dưới `U4` (`DRV8872DDA`) và chú thích vùng công suất/tín hiệu.

*Hình 3.3: Bản vẽ bố trí mạch in PCB 2 lớp (`F.Cu`, `B.Cu`).*

> **[VỊ TRÍ CHÈN ẢNH — Hình 3.4]**
>
> **Nội dung cần chèn:** Ảnh kết xuất mô hình 3D bo mạch PCB từ KiCad 3D Viewer (góc nhìn phối cảnh mặt trên thấy rõ vị trí `U1` DIP-28, `U2` TO-220, `U4` HTSOP-8-1EP, các đầu nối `J1`, `J3`, `J4`, `J5`, nút nhấn và màn hình/header LCD).

*Hình 3.4: Mô hình 3D bo mạch PCB hoàn thiện.*

## 3.4 Thiết kế kiến trúc phần mềm (Firmware)

### 3.4.1 Tổ chức mô-đun và cấu trúc dữ liệu

Do `ATmega8L-8P` chỉ có 8 KB Flash (còn 7680 B cho ứng dụng sau bootloader MiniCore) và 1024 B SRAM [1], firmware được xây dựng theo kiến trúc phân lớp năm mô-đun độc lập kèm tệp điều phối `main.cpp`, sử dụng hoàn toàn kiểu số nguyên cố định độ rộng (`stdint.h`) và truy cập ngoại vi trực tiếp ở mức thanh ghi thay vì phụ thuộc các thư viện nặng như `<Wire.h>` hay đối tượng `String`. Toàn bộ thuật toán cấm sử dụng phép toán dấu phẩy động (`float`, `double`) nhằm tiết kiệm không gian mã nguồn và rút ngắn thời gian thực thi trong vòng lặp điều khiển. Vai trò từng tệp mã nguồn như sau:

- **`include/config.h`:** Tập trung toàn bộ hằng số định thời, tinh chỉnh, ánh xạ bit chân I/O và định nghĩa các kiểu dữ liệu chung (`ControlMode`, `MotorDir`, `SystemState`, `UartCmdType`, `UartCmd`).
- **`src/motor_control.cpp` & `include/motor_control.h`:** Quản lý `Timer1` Fast PWM 8-bit (31,25 kHz), ngõ vào `~FAULT`, trình phục vụ ngắt ngoài `ISR(INT0_vect)` đếm xung Encoder, phép tính RPM nguyên tử và bộ đọc `ADC0` kèm lọc trung bình trượt hàm mũ (EMA).
- **`src/buttons.cpp` & `include/buttons.h`:** Quét, chống dội (30 ms) và phân tách sự kiện cạnh lên, nhấn giữ và nhấn ngắn/nhấn giữ nút `STOP` (1500 ms) cho ba nút nhấn tích cực cao.
- **`src/lcd_i2c.cpp` & `include/lcd_i2c.h`:** Trình điều khiển TWI phần cứng (100 kHz) có giới hạn vòng chờ chống treo bus, khởi tạo LCD `HD44780U` chế độ 4-bit qua `PCF8574T` (`0x20`) và cơ chế bỏ qua khung hình không đổi (diff-skip).
- **`src/uart_cli.cpp` & `include/uart_cli.h`:** Trình điều khiển USART (9600 bps, khung 8N1), bộ đệm dòng lệnh không chặn 24 B, bộ phân tích tám lệnh CLI, chuỗi trợ giúp lưu trong Flash (`PROGMEM`/`PSTR`) và hàm ghi log trạng thái định kỳ.
- **`src/main.cpp`:** Khởi tạo hệ thống (`setup()`), duy trì vòng lặp điều phối không chặn (`loop()`) theo `millis()`, thực thi máy trạng thái chế độ hoạt động, chốt lỗi `~FAULT` và thuật toán ramp.

Trao đổi dữ liệu giữa các mô-đun được chuẩn hóa thông qua ba cấu trúc (`struct`) gọn nhẹ:

1. **`SystemState`:** Lưu trạng thái toàn cục của hệ thống gồm `mode` (`MODE_POT` hoặc `MODE_BTN`), `dir` (`DIR_STOP`, `DIR_FWD`, `DIR_REV`), `signed_pct` (`-100..+100`), `duty_pct` (`0..100` thực tế xuất ra động cơ), `rpm` (`int16_t` tốc độ có dấu từ Encoder), `fault` (cờ chốt lỗi `0`/`1`) và `log_enabled` (cờ bật/tắt xuất log UART).
2. **`ButtonEvents`:** Chuyển giao sự kiện tức thời mỗi chu kỳ `loop()` gồm hai cờ mức đã chống dội (`fwd_held`, `back_held`) và bốn cờ xung một chu kỳ (`fwd_press`, `back_press`, `stop_short`, `mode_toggle`).
3. **`UartCmd`:** Gồm `type` (`UartCmdType`, liệt kê chín giá trị từ `CMD_NONE` đến `CMD_HELP`) và `value` (`int8_t` trong dải `-100..+100` dành riêng cho lệnh `CMD_SET_SPEED`).

Lưu đồ thuật toán của vòng lặp không chặn trong `main.cpp` và sơ đồ máy trạng thái các chế độ hoạt động kèm xử lý lỗi được trình bày lần lượt ở Hình 3.5 và Hình 3.6.

![Lưu đồ thuật toán vòng lặp không chặn trong firmware](figures/fig_02_firmware_flow.png)

*Hình 3.5: Lưu đồ thuật toán vòng lặp không chặn trong firmware.*

![Sơ đồ máy trạng thái các chế độ hoạt động và xử lý lỗi](figures/fig_03_mode_state_machine.png)

*Hình 3.6: Sơ đồ máy trạng thái các chế độ hoạt động và xử lý lỗi.*

Hình 3.5 thể hiện rõ thứ tự ưu tiên bên trong `loop()`: kiểm tra chốt lỗi phần cứng `~FAULT` luôn đứng đầu để cắt công suất ngay lập tức trước mọi thao tác khác, tiếp theo là thu thập sự kiện nút nhấn và lệnh UART không chặn, sau đó mới xét bốn bộ định thời độc lập (`t_rpm`, `t_ramp`, `t_lcd`, `t_log`). Hình 3.6 làm rõ cơ chế **chuyển chế độ bảo toàn giá trị ngõ ra (bumpless transfer)** khi thực thi `CMD_TOGGLE_MODE`: nếu chuyển từ `MODE_POT` sang `MODE_BTN`, firmware gán `btn_target = out` để giữ nguyên mức PWM tức thời thay vì giật về 0%; ngược lại khi chuyển từ `MODE_BTN` sang `MODE_POT`, firmware giữ nguyên chiều quay hiện hành (`pot_dir` theo dấu của `out`) rồi mới ramp dần biên độ về vị trí chiết áp. Ngoài ra, khi khởi động hệ thống luôn ở `MODE_POT` nhưng `pot_dir = DIR_STOP` nhằm ngăn động cơ tự quay ngoài ý muốn dù biến trở đang vặn ở mức cao.

### 3.4.2 Mô-đun điều khiển động cơ, Encoder và ADC (`motor_control.cpp`)

**Tạo xung PWM bằng `Timer1`:** Hàm `motor_init()` cấu hình `Timer1` ở chế độ 8-bit Fast PWM (`WGM12:0 = 5`, tương ứng `WGM10 = 1`, `WGM12 = 1`, giá trị đỉnh `TOP = 255`) với hệ số chia tần $N = 1$ (`CS10 = 1`), tạo tần số sóng mang $f_{\text{PWM}} = 8\,000\,000 / 256 = 31,25\text{ kHz}$ vượt trên ngưỡng nghe của tai người. Ở trạng thái khởi tạo, cả hai bit kết nối chân ngõ ra so sánh `COM1A1` và `COM1B1` đều tắt, còn `PB1` và `PB2` được kéo xuống mức thấp.

Giá trị phần trăm chu kỳ nhiệm vụ `duty` (0–100) được quy đổi sang thanh ghi so sánh `OCR1A` hoặc `OCR1B` bằng phép nhân nguyên trước khi chia theo công thức (3.5) nhằm giữ độ chính xác tối đa:

$$\text{OCR} = \left\lfloor \frac{D_{\%} \times 255}{100} \right\rfloor \tag{3.5}$$

Hàm `motor_drive()` (Đoạn mã 3.1) chỉ kết nối duy nhất một kênh `OC1A` hoặc `OC1B` tương ứng với chiều quay, trong khi chân còn lại luôn giữ cứng ở mức thấp (`0`) để loại trừ hoàn toàn nguy cơ dẫn xung đột ở hai ngõ vào `IN1`/`IN2`. Khi `duty == 0`, cả hai bit `COM1A1`/`COM1B1` đều bị ngắt và đưa `PB1 = PB2 = 0`, tương ứng chế độ thả trôi (coast) của `DRV8872DDA` [2].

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

**Đo tốc độ Encoder qua ngắt ngoài `INT0`:** Chân `PD2` (`ENC_A_PIN`) được kích hoạt ngắt ngoài `INT0` theo cạnh lên (`ISC01 = 1`, `ISC00 = 1` trong thanh ghi `MCUCR` và bật `INT0` trong `GICR`). Mỗi khi có cạnh lên trên kênh A, trình phục vụ ngắt `ISR(INT0_vect)` đọc trực tiếp mức logic của chân `PD3` (`ENC_B_PIN`) để tăng hoặc giảm biến toàn cục `volatile int16_t enc_ticks` (đảo chiều đếm khi đặt cờ tiền xử lý `ENCODER_INVERT_DIR = 1`). Cần lưu ý rõ rằng thiết kế firmware hiện tại chỉ giải mã **1× (một cạnh lên trên kênh A kết hợp mức kênh B)** chứ **không** sử dụng chế độ giải mã 4× quadrature; chân `PD3` (`INT1`) chỉ đóng vai trò chân vào số thông thường.

Hàm `motor_rpm_sample()` (Đoạn mã 3.2) thực hiện đọc và xóa biến `enc_ticks` trong vùng tới hạn (lưu `SREG`, gọi `cli()` rồi khôi phục `SREG`). Thao tác nguyên tử này là bắt buộc trên vi điều khiển 8-bit AVR vì việc đọc/ghi biến `int16_t` mất nhiều chu kỳ máy và có thể bị `ISR(INT0_vect)` chen ngang gây sai lệch nửa cao/nửa thấp 8-bit của biến. Tốc độ RPM được tính hoàn toàn bằng số nguyên 32-bit `int32_t` theo công thức (3.6):

$$\text{RPM} = \left\lfloor \frac{\text{ticks} \times 60\,000}{\text{ENCODER\_PPR} \times T_s} \right\rfloor \tag{3.6}$$

Với cấu hình mặc định `ENCODER_PPR = 330` xung/vòng và cửa sổ lấy mẫu $T_s = 200\text{ ms}$, mẫu số trong (3.6) bằng 66 000, dẫn đến tỷ số quy đổi $\frac{60\,000}{66\,000} = \frac{10}{11} \approx 0,909\text{ RPM/xung}$. Do thực hiện phép chia nguyên cắt phần lẻ, các giá trị đếm nhỏ sẽ bị làm tròn xuống (ví dụ 1 xung trả về 0 RPM, 11 xung trả về 10 RPM, 100 xung trả về 90 RPM thay vì 90,91 RPM), tạo sai số lượng tử tối đa dưới 1 RPM trên mỗi lần đo nhưng hoàn toàn tránh được chi phí của thư viện dấu phẩy động.

**Đọc biến trở `ADC0` và lọc EMA dịch bit:** Bộ chuyển đổi ADC được cấp tham chiếu `AVCC` (`REFS0 = 1`) với hệ số chia tần `clk/128` (`ADPS2:0 = 7`), tạo xung nhịp lấy mẫu 62,5 kHz nằm trong dải khuyến nghị 50–200 kHz để đạt đủ độ phân giải 10-bit của `ATmega8` [1]. Biến tích lũy `pot_acc` lưu giá trị đã nhân hệ số $2^s$ với `POT_SMOOTH_SHIFT` $s = 2$ ($\alpha = 1/4 = 0,25$), được khởi tạo bằng `adc_read() << 2` trong `motor_init()` để đầu ra hội tụ ngay khi cấp nguồn. Việc cập nhật và quy đổi ở mỗi chu kỳ 50 ms (Đoạn mã 3.2) thực hiện theo công thức (3.7):

$$\text{pot\_acc}[k] = \text{pot\_acc}[k-1] - \left\lfloor \frac{\text{pot\_acc}[k-1]}{2^s} \right\rfloor + x[k], \qquad \text{adc}[k] = \left\lfloor \frac{\text{pot\_acc}[k]}{2^s} \right\rfloor \tag{3.7}$$

Sử dụng phép ép kiểu `uint32_t` trong biểu thức `adc * 100 / 1023` ngăn lỗi tràn số nguyên 16-bit (vì $1023 \times 100 = 102\,300 > 65\,535$). Cuối cùng, vùng chết (deadband) `POT_DEADBAND_PCT` = 2% ép mọi giá trị ≤ 2% về 0%, loại bỏ hiện tượng động cơ rít nhẹ hoặc rung khi người dùng vặn chiết áp về tận cùng bên trái nhưng còn điện áp dư nhỏ do điện trở tiếp xúc.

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

Hàm `buttons_init()` đặt ba chân `PD5`, `PD6`, `PD7` ở chế độ ngõ vào không bật pull-up nội (`DDRD &= ~BTN_MASK; PORTD &= ~BTN_MASK;`) do mạch đã có điện trở kéo xuống ngoài `RN1` (1 kΩ). Trong mỗi vòng `loop()`, `buttons_update()` (Đoạn mã 3.3) áp dụng bộ lọc chống dội thời gian cố định `BTN_DEBOUNCE_MS` = 30 ms cho cả ba nút nhấn đồng thời bằng mặt nạ bit: trạng thái `stable` chỉ được cập nhật khi giá trị đọc thô `raw` giữ ổn định trùng với `last_raw` liên tục ít nhất 30 ms.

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

*Đoạn mã 3.3: Cơ chế chống dội 30 ms và phân biệt nhấn ngắn/nhấn giữ nút `STOP` (`buttons_update`).*

Đối với nút `STOP`, biến cờ `stop_hold_fired` đảm bảo sự kiện chuyển chế độ (`mode_toggle`) chỉ kích hoạt đúng **một lần** cho mỗi lượt nhấn giữ khi đạt ngưỡng `BTN_STOP_HOLD_MS` = 1500 ms. Khi người dùng nhả nút sau khi đã đổi chế độ, điều kiện `!stop_hold_fired` không còn đúng nên sự kiện dừng ngắn `stop_short` bị chặn hoàn toàn, tránh dừng đột ngột động cơ ngay lúc vừa chuyển từ `MODE_POT` sang `MODE_BTN` hoặc ngược lại. Ngược lại, khi nhấn ngắn dưới 1500 ms, `main.cpp` gọi tuần tự `CMD_STOP` và `CMD_CLEAR_FAULT` (cho phép xóa chốt lỗi bằng nút `STOP` nếu chân `~FAULT` đã trở về mức cao). Với nút `FWD` và `BACK`, `buttons_update()` đồng thời cung cấp cả cạnh lên (`fwd_press`/`back_press` từ `stable & ~prev`) để đảo chiều ở `MODE_POT` hoặc bước tăng đầu tiên ở `MODE_BTN`, và mức giữ (`fwd_held`/`back_held`) để liên tục cộng/trừ `btn_target` mỗi 50 ms. Trong `main.cpp`, thao tác nhấn đồng thời cả `FWD` và `BACK` sẽ tự hủy (`b.fwd_press != b.back_press` và điều kiện loại trừ ở mức giữ).

### 3.4.4 Mô-đun hiển thị LCD I2C (`lcd_i2c.cpp`)

Trình điều khiển LCD tương tác trực tiếp với khối TWI phần cứng của `ATmega8L-8P` mà không dùng thư viện `<Wire.h>`. Trong `lcd_i2c_init()`, thanh ghi được nạp `TWBR = 32`, `TWSR = 0` (`TWPS = 0`, prescaler bằng 1), cho tốc độ đường truyền chuẩn $f_{\text{SCL}} = \frac{8\,000\,000}{16 + 2 \times 32 \times 1} = 100\text{ kHz}$ [1]. Mọi vòng chờ cờ `TWINT` và bit `TWSTO` đều được giới hạn bởi `TWI_TIMEOUT_LOOPS = 2000U`; nếu dây `SDA`/`SCL` bị lỏng hoặc LCD không gắn vào mạch, hàm tự thoát an toàn sau khi gửi tín hiệu `STOP`, không làm treo vòng lặp điều khiển động cơ.

Mỗi lần ghi `PCF8574T` (`0x20`, khung ghi 8-bit `0x40`) đều kiểm tra mã trạng thái phần cứng gồm `TWI_START` (`0x08`), `TWI_REP_START` (`0x10`), `TWI_MT_SLA_ACK` (`0x18`) và `TWI_MT_DATA_ACK` (`0x28`). Ánh xạ ngõ ra từ `PCF8574T` sang LCD cố định ở dạng phổ biến: `P0 = RS`, `P1 = RW` (luôn 0 vì chỉ ghi), `P2 = E`, `P3 = BL` (luôn bật mức 1), và `P4..P7 = D4..D7`. Chuỗi khởi tạo chế độ 4-bit bám đúng quy trình datasheet `HD44780U` [7]: chờ 60 ms sau cấp nguồn (> 40 ms), bật đèn nền, gửi nibble `0x03` ba lần (trễ 5 ms, 1 ms, 1 ms), gửi `0x02` chuyển chế độ 4-bit, sau đó gửi bốn lệnh 1 B gồm `0x28` (4-bit, 2 dòng, ma trận 5×8), `0x0C` (bật hiển thị, tắt con trỏ), `0x06` (tự tăng con trỏ, không dịch khung) và `0x01` (xóa màn hình, trễ 2 ms).

Bản tin hiển thị có định dạng cố định 2 dòng × 16 ký tự để tránh dư ký tự cũ khi giá trị thay đổi độ dài chữ số:

- **Dòng 0 (địa chỉ DDRAM `0x80`):** `M:POT D:FWD 075%` — trong đó chế độ là `POT` hoặc `BTN`, trạng thái là `FWD`, `REV`, `STP` hoặc `FLT` (ưu tiên `FLT` khi `state->fault = 1`), và `duty_pct` định dạng ba chữ số có đệm số 0.
- **Dòng 1 (địa chỉ DDRAM `0xC0`):** `SPD: +0125 RPM  ` — hiển thị dấu `+`/`-` cùng bốn chữ số tốc độ Encoder (kẹp cực đại ở 9999).

Nhằm giảm tải cho bus I2C và loại bỏ hiện tượng nhấp nháy màn hình, `lcd_i2c_update()` lưu hai mảng bộ đệm tĩnh `prev0[16]` và `prev1[16]` (cơ chế diff-skip). Nếu toàn bộ 32 ký tự không đổi so với khung hình trước đó, hàm lập tức trả về mà không phát bất kỳ giao dịch I2C nào. Nhờ vậy, khi động cơ giữ tốc độ ổn định, thời gian CPU dành cho tác vụ LCD gần như bằng không. Khi khung hình thay đổi, một lượt vẽ lại toàn bộ 2 dòng (2 B lệnh địa chỉ + 32 B dữ liệu = 34 B dữ liệu LCD, mỗi giá trị 8-bit cần 4 lần gọi `pcf_write()` để tạo cạnh xuống `E`) phát tổng cộng 136 giao dịch I2C (~27 ms ở tốc độ 100 kHz); nếu có lỗi truyền giữa chừng, hàm thoát sớm mà không cập nhật `prev0`/`prev1`, đảm bảo hệ thống tự thử vẽ lại ở chu kỳ 200 ms kế tiếp.

### 3.4.5 Mô-đun giao diện dòng lệnh UART CLI (`uart_cli.cpp`)

Khối USART được cấu hình ở tốc độ 9600 bps, khung 8N1 với `UBRRH = 0` (`URSEL = 0`), `UBRRL = 51` (`U2X = 0`), `UCSRB = (1 << RXEN) | (1 << TXEN)` và `UCSRC = (1 << URSEL) | (1 << UCSZ1) | (1 << UCSZ0)` [1]. Tốc độ baud thực tế đạt $8\,000\,000 / (16 \times 52) \approx 9615,38\text{ bps}$, sai số chỉ +0,16%, nằm xa trong biên dung sai cho phép của giao tiếp nối tiếp bất đồng bộ. Việc tách biệt truy cập `UBRRH` và `UCSRC` thông qua bit `URSEL` là chi tiết đặc thù bắt buộc trên `ATmega8` vì hai thanh ghi này dùng chung địa chỉ I/O [1].

Hàm `uart_poll_cmd()` nhận ký tự theo cơ chế không chặn (kiểm tra cờ `RXC` trong `UCSRA`), gom vào bộ đệm dòng `s_line[UART_LINE_MAX]` có kích thước 24 B (tối đa 23 ký tự nội dung + `'\0'`). Nếu dòng lệnh dài quá biên, cờ `s_line_overflow` được dựng lên và toàn bộ dòng bị hủy cho đến khi gặp ký tự kết thúc `\r` hoặc `\n`, tránh thực thi nhầm lệnh bị cắt cụt. Bộ phân tích `uart_parse_line()` bỏ qua khoảng trắng đầu dòng, chuẩn hóa chữ hoa/chữ thường và hỗ trợ đầy đủ 8 lệnh CLI trình bày trong Bảng 3.3.

*Bảng 3.3: Tập lệnh giao diện dòng lệnh UART CLI (9600 bps, 8N1, không phân biệt hoa/thường)*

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

Toàn bộ văn bản trợ giúp (`s_help`, 227 B) và nhãn trường của dòng log trạng thái (`MODE=`, `DIR=`, `PWM=`, `RPM=`, `FLT=`, khoảng 50 B) đều đặt trong Flash bằng `PROGMEM`/`PSTR` rồi xuất qua `pgm_read_byte()`, giúp tiết kiệm gần 280 B SRAM (trên tổng số 1024 B của `ATmega8L-8P`). Bản tin log định kỳ có dạng `MODE=POT DIR=STP PWM=0% RPM=0 FLT=0\r\n`, thuận tiện cho việc theo dõi trực quan trên Serial Monitor lẫn phân tích tự động bằng script trên máy tính. Về mặt định thời, hàm truyền `uart_tx_byte()` hiện dùng vòng lặp chờ bit `UDRE`: ở 9600 bps mỗi ký tự tốn khoảng 1,04 ms, nên một dòng log dài 37–43 B sẽ chiếm thời gian chờ CPU khoảng 39–45 ms. Khoảng thời gian này vẫn nhỏ hơn chu kỳ `ENCODER_SAMPLE_MS` = 200 ms và `UART_LOG_INTERVAL_MS` = 500 ms, nhưng nếu trùng thời điểm vẽ lại LCD (~27 ms) ở bội chung 1000 ms thì tổng thời gian xử lý một vòng `loop()` có thể chạm 66–72 ms và làm trễ nhẹ một nhịp ramp 50 ms; khi cần ưu tiên tối đa chu kỳ đáp ứng, người dùng có thể tạm tắt log bằng lệnh `L`.

### 3.4.6 Lập lịch tác vụ `millis()` và tổng hợp cấu hình hệ thống

Vòng lặp `loop()` điều phối bốn tác vụ chu kỳ bằng phép so sánh không dấu `now - t_task >= PERIOD` và cập nhật mốc thời gian theo kiểu cộng dồn (`t_task += PERIOD`) thay vì gán `t_task = now`. Kỹ thuật này mang lại hai lợi ích: xử lý an toàn trường hợp biến `millis()` 32-bit tràn vòng sau khoảng 49,7 ngày, đồng thời hạn chế sai số trôi pha tích lũy giữa các cửa sổ đo `ENCODER_SAMPLE_MS` và nhịp `RAMP_INTERVAL_MS`. Thời gian tăng tốc danh định từ 0% lên 100% (hoặc giảm từ 100% về 0%) được xác định bởi công thức (3.8):

$$t_{\text{ramp}} = \frac{100}{\Delta D} \times T_{\text{ramp}} = \frac{100}{2} \times 50\text{ ms} = 2500\text{ ms} = 2,5\text{ s} \tag{3.8}$$

Tổng hợp chu kỳ định thời các tác vụ và các hằng số cấu hình chính trích từ `firmware/include/config.h` được liệt kê trong Bảng 3.4.

*Bảng 3.4: Bảng định thời các tác vụ `millis()` và ánh xạ cấu hình firmware (`firmware/include/config.h`)*

| Nhóm cấu hình | Hằng số / Tác vụ | Giá trị | Đơn vị | Chức năng / Ảnh hưởng vận hành |
| :--- | :--- | :---: | :---: | :--- |
| Tác vụ định thời | `RAMP_INTERVAL_MS` (`t_ramp`) | 50 | ms | Đọc biến trở (EMA), cập nhật `out` theo `±RAMP_STEP_PCT` và gọi `motor_drive(out)` |
| Tác vụ định thời | `ENCODER_SAMPLE_MS` (`t_rpm`) | 200 | ms | Đọc nguyên tử `enc_ticks`, tính `state.rpm` nguyên (`int32_t`) |
| Tác vụ định thời | `LCD_REFRESH_MS` (`t_lcd`) | 200 | ms | Định dạng 2×16 ký tự và gửi qua I2C khi khung hình thay đổi (diff-skip) |
| Tác vụ định thời | `UART_LOG_INTERVAL_MS` (`t_log`) | 500 | ms | Xuất dòng log trạng thái khi `state.log_enabled = 1` |
| Tham số điều khiển | `RAMP_STEP_PCT` | 2 | % | Bước thay đổi PWM mỗi 50 ms (0–100% trong 2,5 s) |
| Tham số điều khiển | `POT_SMOOTH_SHIFT` | 2 | — | Dịch bit lọc EMA ($\alpha = 1/4 = 0,25$); `POT_DEADBAND_PCT` = 2% |
| Tham số nút nhấn | `BTN_DEBOUNCE_MS` | 30 | ms | Ngưỡng chống dội mức ổn định cho `FWD`, `STOP`, `BACK` |
| Tham số nút nhấn | `BTN_STOP_HOLD_MS` | 1500 | ms | Thời gian giữ nút `STOP` để đổi chế độ `MODE_POT` ↔ `MODE_BTN` |
| Tham số Encoder | `ENCODER_PPR` / `ENCODER_INVERT_DIR` | 330 / 0 | xung/vòng / — | Giá trị mặc định cần hiệu chỉnh theo động cơ thực; đảo dấu RPM khi đặt 1 |
| Thông số phần cứng | `F_CPU_HZ` / `LCD_I2C_ADDR` / `UART_BAUD` | 8 000 000 / `0x20` / 9600 | Hz / — / bps | Xung nhịp MCU, địa chỉ 7-bit `PCF8574T` và tốc độ truyền UART |

Các hằng số trong Bảng 3.4 được tập trung hoàn toàn trong một tệp `config.h` duy nhất, nên khi thay thế động cơ có số xung Encoder khác 330 xung/vòng, đảo cực đấu nối kênh A/B hoặc cần thay đổi độ dốc tăng tốc (`t_ramp`), người vận hành chỉ cần chỉnh sửa tại `config.h` và biên dịch lại mà không phải can thiệp vào logic của các mô-đun ngoại vi.
