# TÓM TẮT

Báo cáo trình bày thiết kế phần cứng và phần mềm cho hệ thống điều khiển, giám sát tốc độ động cơ điện một chiều (DC) chổi than. Hệ thống dùng vi điều khiển ATmega8L-8P và IC cầu H DRV8872DDA. Đề tài hướng tới một mạch in (PCB) hai lớp nhỏ gọn kèm firmware tối ưu tài nguyên. Firmware thực hiện điều chế độ rộng xung (PWM), đảo chiều, tăng/giảm tốc mượt, đo tốc độ vòng quay, giám sát đa kênh và khóa công suất khi `~FAULT` xuống thấp.

Về phần cứng, đề tài đã thiết kế PCB 2 lớp trên KiCad với kích thước 85,00 mm × 85,68 mm. Bo mạch có 44 dấu chân linh kiện, 415 đoạn mạch với ba độ rộng 0,4 / 1,0 / 2,0 mm và 64 lỗ xuyên. Đề tài đã xuất bộ tệp Gerber (`HuyThuan.zip`). Tuy nhiên, đề tài chưa có báo cáo ERC/DRC chính thức và chưa đo kiểm thực nghiệm. Bo mạch tích hợp nguồn ổn áp tuyến tính LM7805, tầng công suất DRV8872DDA và bộ mở rộng I2C PCF8574T. Bộ mở rộng PCF8574T điều khiển màn hình LCD 16×2 WC1602A; bo mạch còn có biến trở điều tốc, ba nút nhấn, đầu nối Encoder và cổng UART.

Về phần mềm, firmware được tổ chức thành các mô-đun C/C++ trên PlatformIO/MiniCore (8 MHz). Mã nguồn điều khiển ngoại vi trực tiếp ở mức thanh ghi trong vòng lặp không chặn. Hệ thống phát PWM 31,25 kHz và lọc trung bình trượt hàm mũ (EMA) bằng số nguyên. Firmware đếm xung Encoder qua ngắt ngoài `INT0`, hỗ trợ giao diện dòng lệnh UART 9600 bps và khóa công suất khi `~FAULT` xuống thấp. Bản biên dịch thành công với 0 cảnh báo. Flash dùng 4068 / 7680 B (53,0%). SRAM dùng 156 / 1024 B (15,2%). Mã nguồn không dùng `String`, `float`, `double` hay `<Wire.h>`. Bộ kiểm thử gồm 11 ca (`TC01`–`TC11`) cho giai đoạn đo kiểm thực nghiệm.

**Từ khóa:** ATmega8L-8P, DRV8872DDA, điều khiển động cơ DC, PWM, Encoder, PCB hai lớp.

---

# DANH MỤC TỪ VIẾT TẮT

| Từ viết tắt | Dạng đầy đủ (tiếng Anh) | Nghĩa tiếng Việt |
| :--- | :--- | :--- |
| **ADC** | Analog-to-Digital Converter | Bộ chuyển đổi tương tự – số |
| **BJT** | Bipolar Junction Transistor | Transistor lưỡng cực |
| **BOM** | Bill of Materials | Danh mục linh kiện |
| **CLI** | Command-Line Interface | Giao diện dòng lệnh |
| **DIP** | Dual In-line Package | Kiểu đóng gói cắm lỗ hai hàng chân |
| **DRC** | Design Rule Check | Kiểm tra quy tắc thiết kế mạch in |
| **EMA** | Exponential Moving Average | Trung bình trượt hàm mũ |
| **ERC** | Electrical Rules Check | Kiểm tra quy tắc điện |
| **I2C** | Inter-Integrated Circuit | Giao tiếp nối tiếp hai dây giữa các IC |
| **ISP** | In-System Programming | Lập trình nạp trong mạch |
| **ISR** | Interrupt Service Routine | Trình phục vụ ngắt |
| **LCD** | Liquid Crystal Display | Màn hình tinh thể lỏng |
| **LED** | Light-Emitting Diode | Đi-ốt phát quang |
| **MCU** | Microcontroller Unit | Đơn vị vi điều khiển |
| **OCP** | Over-Current Protection | Bảo vệ quá dòng |
| **PCB** | Printed Circuit Board | Mạch in |
| **PPR** | Pulses Per Revolution | Số xung trên một vòng quay |
| **PWM** | Pulse-Width Modulation | Điều chế độ rộng xung |
| **RPM** | Revolutions Per Minute | Số vòng trên phút |
| **SMD** | Surface-Mount Device | Linh kiện dán bề mặt |
| **TSD** | Thermal Shutdown | Tự ngắt bảo vệ quá nhiệt |
| **TWI** | Two-Wire Interface | Giao diện hai dây (tương thích I2C trên AVR) |
| **UART** | Universal Asynchronous Receiver-Transmitter | Bộ thu phát nối tiếp bất đồng bộ đa dụng |
| **UVLO** | Under-Voltage Lockout | Khóa bảo vệ khi sụt áp nguồn |

---

# DANH MỤC HÌNH VẼ

| Số hiệu | Tên hình | Vị trí |
| :--- | :--- | :--- |
| **Hình 2.1** | Sơ đồ khối ngoại vi liên quan trên vi điều khiển ATmega8L-8P và IC cầu H DRV8872DDA | Chương 2, Mục 2.1.2 |
| **Hình 2.2** | Dạng sóng PWM điều khiển động cơ DC và xung vuông hai pha A/B từ Encoder quang | Chương 2, Mục 2.2.2 |
| **Hình 3.1** | Sơ đồ khối tổng thể hệ thống | Chương 3, Mục 3.1.1 |
| **Hình 3.2** | Sơ đồ nguyên lý mạch tổng thể thiết kế trên KiCad | Chương 3, Mục 3.2 |
| **Hình 3.3** | Bản vẽ bố trí mạch in PCB 2 lớp (`F.Cu`, `B.Cu`) | Chương 3, Mục 3.3 |
| **Hình 3.4** | Mô hình 3D bo mạch PCB | Chương 3, Mục 3.3 |
| **Hình 3.5** | Lưu đồ thuật toán vòng lặp không chặn trong firmware | Chương 3, Mục 3.4.1 |
| **Hình 3.6** | Sơ đồ máy trạng thái các chế độ hoạt động và xử lý lỗi | Chương 3, Mục 3.4.1 |
| **Hình 4.1** | Biểu đồ phân bổ tài nguyên bộ nhớ Flash và SRAM trên ATmega8L-8P | Chương 4, Mục 4.1 |
| **Hình 4.2** | Ảnh bo mạch PCB thực tế sau khi hàn lắp và đấu nối nguồn J4, động cơ/Encoder J1, LCD DS1 | Chương 4, Mục 4.2 |
| **Hình 4.3** | Dạng sóng PWM thực tế tại chân OC1A và OC1B đo bằng dao động ký | Chương 4, Mục 4.2 |
| **Hình 4.4** | Giao diện Serial Terminal và màn hình LCD 16×2 trong quá trình vận hành thực tế | Chương 4, Mục 4.2 |

---

# DANH MỤC BẢNG BIỂU

| Số hiệu | Tên bảng | Vị trí |
| :--- | :--- | :--- |
| **Bảng 1.1** | Yêu cầu kỹ thuật định lượng của hệ thống | Chương 1, Mục 1.2 |
| **Bảng 2.1** | Bảng chân trị điều khiển mạch cầu H DRV8872DDA | Chương 2, Mục 2.1.2 |
| **Bảng 2.2** | Cơ chế bảo vệ phần cứng tích hợp trên IC cầu H DRV8872DDA | Chương 2, Mục 2.1.2 |
| **Bảng 2.3** | So sánh giải mã Encoder 1× cạnh lên kênh A và giải mã vuông pha 4× | Chương 2, Mục 2.2.2 |
| **Bảng 2.4** | Tổng hợp thông số kỹ thuật và lưu ý thiết kế các linh kiện chính | Chương 2, Mục 2.5 |
| **Bảng 3.1** | So sánh các phương án thiết kế chính theo yêu cầu kỹ thuật | Chương 3, Mục 3.1.2 |
| **Bảng 3.2** | Phân bổ toàn bộ 28 chân vi điều khiển `U1` (`ATmega8L-8P`, PDIP-28) | Chương 3, Mục 3.1.3 |
| **Bảng 3.3** | Tóm tắt các khối mạch nguyên lý và linh kiện chính | Chương 3, Mục 3.2.6 |
| **Bảng 3.4** | Tập lệnh giao diện dòng lệnh UART CLI (9600 bps, 8N1, không phân biệt hoa/thường) | Chương 3, Mục 3.4.5 |
| **Bảng 3.5** | Định thời `millis()` và cấu hình firmware (`firmware/include/config.h`) | Chương 3, Mục 3.4.6 |
| **Bảng 4.1** | Kết quả biên dịch firmware và kiểm tra tài nguyên trên ATmega8L-8P | Chương 4, Mục 4.1 |
| **Bảng 4.2** | Kịch bản kiểm thử chức năng 11 ca TC01–TC11 | Chương 4, Mục 4.2 |
| **Bảng A.1** | Danh mục linh kiện (BOM) đầy đủ trên bo mạch PCB (44 linh kiện) | Phụ lục A |
| **Bảng B.1** | Ánh xạ các thanh ghi ATmega8L-8P sử dụng trực tiếp trong firmware | Phụ lục B |
| **Bảng C.1** | Phiếu ghi kết quả đo đặc tính PWM và tốc độ động cơ theo chu kỳ nhiệm vụ đặt | Phụ lục C |
| **Bảng C.2** | Phiếu ghi kết quả kiểm thử dòng tải, nhiệt độ IC và sai số đo tốc độ | Phụ lục C |

---

# CHƯƠNG 1: MỞ ĐẦU

## 1.1 Đặt vấn đề và tính cấp thiết

Động cơ điện một chiều (DC) chổi than được dùng rộng rãi trong cơ cấu truyền động nhỏ, mô hình thí nghiệm và thiết bị tự động hóa cơ bản. Cấu tạo đơn giản, dễ đảo chiều và điều chỉnh tốc độ bằng điện áp phần ứng là ưu điểm chính của loại động cơ này. Bài toán điều khiển động cơ DC không dừng ở việc thay đổi tốc độ. Hệ thống còn cần khởi động và giảm tốc êm để hạn chế dòng khởi động. Hệ thống cũng cần giám sát tốc độ trục thực tế và tương tác linh hoạt tại chỗ lẫn từ máy tính. Cuối cùng, hệ thống phải ngắt công suất khi phát hiện lỗi nguồn, quá dòng hoặc quá nhiệt.

Các mạch cầu H lắp rời bằng transistor lưỡng cực (BJT) hoặc MOSFET rời chiếm nhiều diện tích. Chúng đòi hỏi mạch kích phức tạp và dễ hư hỏng khi trùng dẫn hoặc kẹt trục. Ngược lại, IC cầu H tích hợp DRV8872DDA của Texas Instruments gộp bốn MOSFET công suất. IC có dải điện áp động cơ $V_M$ từ 6,5 V đến 45 V và dòng đỉnh 3,6 A [2]. IC hỗ trợ điều chế độ rộng xung (PWM) tới 100 kHz. IC tích hợp sẵn khóa sụt áp (UVLO). IC cũng có bảo vệ quá dòng (OCP). Chức năng tự ngắt quá nhiệt (TSD) bảo vệ IC khi nhiệt độ vượt giới hạn. Chân `~FAULT` báo lỗi cho vi điều khiển [2].

Vi điều khiển ATmega8L-8P thuộc họ AVR 8-bit và dùng kiểu đóng gói cắm lỗ DIP-28 [1]. Chip tích hợp sẵn `Timer1` xuất PWM, bộ chuyển đổi tương tự – số (ADC) 10-bit và ngắt ngoài `INT0` [1]. Chip cũng có giao tiếp hai dây (TWI/I2C) [1]. Bộ thu phát bất đồng bộ (USART) đảm nhiệm kênh nối tiếp [1]. Nhờ đó, một mạch in (PCB) hai lớp gọn nhẹ có thể đảm nhiệm toàn bộ chức năng điều khiển và giám sát.

Thách thức kỹ thuật chính của phương án này là giới hạn bộ nhớ nghiêm ngặt của ATmega8L-8P. Chip chỉ có 8 KB Flash, tức 7680 B khả dụng sau bootloader MiniCore, và 1024 B SRAM [1]. Phần mềm dựa trên thư viện cấp cao như `<Wire.h>`, chuỗi động `String` hoặc phép toán dấu phẩy động dễ tràn bộ nhớ. Các thư viện này cũng có thể gây treo vòng lặp khi bus giao tiếp gặp lỗi. Vì vậy, đề tài *“Thiết kế hệ thống điều khiển và giám sát tốc độ động cơ DC sử dụng vi điều khiển ATmega8L-8P và IC cầu H DRV8872DDA”* được thực hiện. Mục tiêu là xây dựng đồng bộ một thiết kế PCB hai lớp và bộ firmware điều khiển mức thanh ghi. Firmware vận hành không chặn và dễ kiểm chứng theo từng phân hệ.

## 1.2 Mục tiêu đề tài

**Mục tiêu tổng quát:** Thiết kế phần cứng mạch in hai lớp. Xây dựng firmware tối ưu cho hệ thống điều khiển, giám sát tốc độ động cơ DC chổi than dùng ATmega8L-8P và DRV8872DDA. Thiết kế kèm bộ kịch bản kiểm thử cho giai đoạn đo kiểm thực nghiệm.

Từ mục tiêu tổng quát, đề tài xác lập năm mục tiêu cụ thể:

- **`MT1` — Thiết kế mạch nguyên lý và mạch in PCB 2 lớp trên KiCad:** Thiết kế sơ đồ nguyên lý và bố trí bo mạch hai lớp tách biệt vùng công suất với vùng tín hiệu. Hệ thống gồm ATmega8L-8P, DRV8872DDA, khối nguồn ổn áp, Encoder và LCD I2C. Đề tài đã xuất bộ tệp sản xuất Gerber.
- **`MT2` — Điều khiển động cơ DC bằng PWM 31,25 kHz, đảo chiều, tăng/giảm tốc mượt và hai chế độ hoạt động:** Cấu hình `Timer1` xuất xung PWM tần số 31,25 kHz trên ngưỡng nghe được. Hệ thống hỗ trợ chế độ thả trôi khi dừng, đảo chiều an toàn và tăng/giảm tốc theo đường dốc (ramp). Tốc độ được bảo toàn khi chuyển giữa chế độ biến trở `MODE_POT` và chế độ nút nhấn/UART `MODE_BTN`.
- **`MT3` — Đo tốc độ Encoder qua ngắt ngoài và lọc số EMA cho biến trở:** Đếm xung bộ mã hóa vòng quay (Encoder) bằng ngắt ngoài `INT0` và xác định chiều quay từ kênh B. Số xung được đọc nguyên tử trong cửa sổ thời gian cố định. Áp dụng bộ lọc trung bình trượt hàm mũ (EMA) bằng số nguyên cho tín hiệu ADC từ biến trở điều tốc.
- **`MT4` — Giám sát đa kênh LCD 16×2 I2C, UART CLI và bảo vệ lỗi phần cứng `~FAULT`:** Triển khai trình điều khiển I2C qua chip mở rộng PCF8574T [3], [4] tới màn hình LCD 16×2 WC1602A [7], [8]. Trình điều khiển có cơ chế thoát chờ chống treo bus. Xây dựng giao diện dòng lệnh UART (CLI) kèm xuất log định kỳ. Logic chốt lỗi khóa công suất khi chân `~FAULT` xuống thấp; việc thăm dò được thực hiện bằng phần mềm trong `loop()`.
- **`MT5` — Tối ưu firmware, không cảnh báo và xây dựng kịch bản kiểm thử:** Đảm bảo mã nguồn không sử dụng `String`, `float`, `double` hay `<Wire.h>`. Firmware biên dịch sạch, không cảnh báo và nằm trong giới hạn Flash, SRAM của ATmega8L-8P. Đề tài thiết lập bộ 11 ca kiểm thử và khung đánh giá sai số cho giai đoạn đo kiểm.

Bảng 1.1 tổng hợp mười yêu cầu kỹ thuật định lượng của hệ thống. Các giá trị trong bảng là mục tiêu thiết kế kèm phương pháp kiểm chứng tương ứng. Chúng chưa phải kết quả đo thực nghiệm trên bàn thí nghiệm; số liệu đo sẽ được bổ sung trong giai đoạn kiểm tra phần cứng.

*Bảng 1.1: Yêu cầu kỹ thuật định lượng của hệ thống*

| STT | Chỉ tiêu kỹ thuật | Giá trị mục tiêu | Phương pháp kiểm chứng |
| :--- | :--- | :--- | :--- |
| 1 | Nguồn cấp động cơ và logic | `VM` từ `6,5–45 V` cho `DRV8872DDA`; `V_IN` cho `LM7805` trong `7–35 V`; nhánh logic `5 V ± 0,2 V` | Kiểm tra sơ đồ nguyên lý và đo đồng hồ vạn năng khi cấp nguồn |
| 2 | Xung nhịp vi điều khiển | `8 MHz` (`ATmega8L-8P`) | Kiểm tra cấu hình fuse/PlatformIO và đo dao động ký |
| 3 | Tần số và độ phân giải PWM | `31,25 kHz`, 8-bit (`0–255`), trên ngưỡng nghe `20 kHz` | Kiểm tra cấu hình `Timer1` và đo dao động ký tại `OC1A`/`OC1B` |
| 4 | Dải điều khiển và tăng/giảm tốc mượt | `0–100%`, ramp `±2%` mỗi `50 ms` (`0–100%` trong `2,5 s`) | Kiểm tra mã nguồn và quan sát nhật ký UART khi đổi tốc độ |
| 5 | Đo tốc độ Encoder | `INT0` giải mã `1×`, `T_s = 200 ms`, độ phân giải lý thuyết `≈ 0,91 RPM` (`PPR = 330`) | Tính toán lý thuyết và đối chiếu đồng hồ đo tốc độ tham chiếu |
| 6 | Giao tiếp LCD I2C | `100 kHz` (Standard-mode), có giới hạn chờ chống treo bus | Kiểm tra thanh ghi `TWI` và thử ngắt kết nối dây `SDA`/`SCL` |
| 7 | Giao tiếp UART CLI | `9600 bps`, `8N1`, sai số baud lý thuyết `< 2%` | Tính toán thanh ghi `UBRR` và kiểm thử trên Serial Terminal |
| 8 | Bảo vệ lỗi phần cứng `~FAULT` | Chốt lỗi và ngắt PWM khi `PD4` xuống mức thấp | Kéo thử `PD4` xuống `GND` trong kịch bản kiểm thử |
| 9 | Bộ nhớ và chất lượng mã nguồn | Flash `≤ 7680 B`, SRAM `≤ 1024 B`, `0` cảnh báo, không dùng `String`/`float`/`double`/`<Wire.h>` | Biên dịch PlatformIO/MiniCore và quét tĩnh mã nguồn |
| 10 | Kích thước mạch in PCB 2 lớp | `≤ 100 mm × 100 mm` | Kiểm tra tệp thiết kế PCB trên KiCad |

## 1.3 Đối tượng và phạm vi nghiên cứu

**Đối tượng nghiên cứu:** Hệ thống điều khiển và giám sát tốc độ động cơ DC chổi than có gắn Encoder quang tăng dần hai kênh A/B. Hệ thống xây dựng trên vi điều khiển ATmega8L-8P ($f_{\text{CPU}} = 8\text{ MHz}$), IC cầu H DRV8872DDA, màn hình LCD 16×2 giao tiếp I2C qua PCF8574T và kênh UART.

**Phạm vi thực hiện của đề tài:**

- Thiết kế sơ đồ nguyên lý, tính toán kiểm chứng các linh kiện thụ động chủ chốt và bố trí PCB hai lớp (`85,00 mm × 85,68 mm`). Xuất gói dữ liệu sản xuất Gerber trên phần mềm KiCad.
- Xây dựng firmware hoàn chỉnh theo kiến trúc mô-đun C/C++ trên PlatformIO/MiniCore. Firmware gồm điều khiển PWM, ramp, hai chế độ vận hành, đo xung Encoder, lọc EMA biến trở, hiển thị LCD I2C, điều khiển và giám sát UART CLI cùng bảo vệ lỗi `~FAULT`.
- Kiểm chứng tĩnh mã nguồn, biên dịch kiểm tra tài nguyên bộ nhớ Flash/SRAM và phân tích các sai số lý thuyết. Xây dựng bộ 11 ca kiểm thử (`TC01`–`TC11`) cùng khung bảng đo thực nghiệm.

**Giới hạn và các nội dung chưa thực hiện:**

- **Cấu trúc điều khiển vòng hở có giám sát tốc độ:** Ở phiên bản hiện tại, tín hiệu Encoder chỉ dùng để đo và hiển thị tốc độ quay (RPM) trên LCD/UART. Đề tài **chưa** triển khai bộ điều khiển vòng kín PI/PID để tự động bù tải khi mô-men hoặc điện áp nguồn thay đổi.
- **Giải mã Encoder 1×:** Firmware chỉ kích hoạt ngắt ngoài `INT0` (`PD2`) và đọc mức logic chân `PD3`. Đề tài **chưa** kích hoạt ngắt `INT1` cho giải mã 4× quadrature. Tham số `ENCODER_PPR` mặc định 330 xung/vòng và cố định trong tệp `config.h`. Ngưỡng chết biến trở `POT_DEADBAND_PCT = 2` được định nghĩa trong `motor_control.cpp`.
- **Chưa có dữ liệu đo thực nghiệm:** Tại thời điểm lập báo cáo, bo mạch chưa được hàn lắp để đo bằng đồng hồ vạn năng, dao động ký hay đồng hồ đo tốc độ tham chiếu. Đề tài cũng chưa có báo cáo ERC/DRC chính thức từ KiCad và ảnh chụp phần cứng vận hành. Các số liệu còn thiếu được đánh dấu một lần tại nơi trình bày chính trong các chương sau.
- **Bảo vệ `~FAULT` bằng phần mềm:** Chân `~FAULT` được thăm dò trong `loop()` thay vì qua ngắt. Khi vòng lặp bị chặn bởi truyền UART hoặc cập nhật LCD, firmware có thể bỏ sót xung quá dòng thoáng qua khoảng 3 ms của `DRV8872DDA`.

## 1.4 Phương pháp thực hiện

Để bảo đảm tính nhất quán giữa thiết kế phần cứng, phần mềm và quy trình đánh giá, đề tài áp dụng chuỗi bốn bước kỹ thuật sau:

1. **Khảo sát tài liệu kỹ thuật và lựa chọn linh kiện:** Thu thập và đối chiếu thông số giới hạn từ datasheet của vi điều khiển ATmega8L-8P [1] và IC cầu H DRV8872DDA [2]. Khảo sát bộ mở rộng I/O PCF8574T [3], [4], các linh kiện nguồn bảo vệ và bộ điều khiển màn hình LCD [7], [8].
2. **Thiết kế mạch nguyên lý và PCB trên KiCad:** Xây dựng sơ đồ nguyên lý theo từng khối chức năng. Kiểm chứng giá trị linh kiện gồm điện trở kéo lên I2C, hạn dòng đèn nền và điều kiện áp/nhiệt của ổn áp tuyến tính. Sau đó bố trí linh kiện, đi dây trên mạch in hai lớp và xuất gói tệp Gerber.
3. **Lập trình firmware mô-đun trên PlatformIO/MiniCore:** Tổ chức mã nguồn C/C++ tách biệt theo chức năng gồm `config.h`, `motor_control`, `buttons`, `lcd_i2c`, `uart_cli` và `main.cpp`. Mã nguồn dùng thanh ghi phần cứng trực tiếp và kiểu số nguyên cố định độ rộng. Vòng lặp được lập lịch không chặn bằng `millis()`.
4. **Biên dịch kiểm tra tĩnh, thiết lập kịch bản kiểm thử và phân tích sai số lý thuyết:** Biên dịch firmware bằng `pio.exe run -d firmware`. Kết quả biên dịch xác nhận trạng thái thành công, mức sử dụng Flash/SRAM và 0 cảnh báo. Quét tĩnh mã nguồn để loại trừ các token cấm `String`, `float`, `double` và `<Wire.h>`. Đề tài tính toán các giới hạn sai số lý thuyết gồm độ phân giải đo RPM, sai số baud UART và lượng tử hóa PWM 8-bit. Quy trình kiểm thử `TC01`–`TC11` được xây dựng để chuẩn bị cho giai đoạn đo kiểm phần cứng.

## 1.5 Bố cục báo cáo

Ngoài phần mở đầu gồm Tóm tắt, các danh mục tra cứu và Chương 1, báo cáo gồm bốn chương tiếp theo, danh mục Tài liệu tham khảo và ba phụ lục:

- **Chương 1 — Mở đầu:** Trình bày bài toán thực tiễn, mục tiêu `MT1`–`MT5`, đối tượng và phạm vi giới hạn, phương pháp thực hiện cùng bố cục báo cáo.
- **Chương 2 — Tổng quan và cơ sở lý thuyết:** Trình bày nguyên lý điều khiển động cơ DC bằng PWM và cầu H DRV8872DDA. Chương cũng trình bày cơ sở đo tốc độ Encoder và lọc số EMA. Phần sau giới thiệu kiến trúc ngoại vi ATmega8L-8P, giao thức TWI/I2C và UART, cùng bảng tổng hợp thông số bảy nhóm linh kiện chính.
- **Chương 3 — Thiết kế hệ thống phần cứng và phần mềm:** Mô tả kiến trúc tổng thể và phân bổ 28 chân ATmega8L-8P. Chương này trình bày thiết kế mạch nguyên lý và tính toán kiểm chứng linh kiện. Chương cũng trình bày thông số PCB hai lớp trên KiCad, kiến trúc mô-đun, lưu đồ vòng lặp không chặn và máy trạng thái. Phần chi tiết cài đặt các mô-đun firmware nằm ở cuối chương.
- **Chương 4 — Kết quả thiết kế, kiểm tra trên máy và kế hoạch đo kiểm:** Báo cáo kết quả biên dịch và tài nguyên bộ nhớ đã kiểm chứng trên máy. Chương này trình bày bộ 11 ca kiểm thử (`TC01`–`TC11`), kế hoạch đo kiểm thực nghiệm và phân tích sai số định lượng lý thuyết. Phần cuối chương tổng hợp các hạn chế kỹ thuật cần lưu ý khi vận hành.
- **Chương 5 — Kết luận và hướng phát triển:** Đối chiếu kết quả với từng mục tiêu `MT1`–`MT5`, tách rõ phần đã hoàn thành và phần chờ đo kiểm. Chương này đề xuất các hướng nâng cấp tiếp theo như điều khiển vòng kín PID, giải mã Encoder 4× và cải tiến tầng nguồn.
- **Tài liệu tham khảo:** Liệt kê 12 nguồn tài liệu kỹ thuật, datasheet và đặc tả giao thức chuẩn IEEE đã trích dẫn trong báo cáo.
- **Ba phụ lục:** Phụ lục A cung cấp danh mục linh kiện (BOM) đầy đủ 44 linh kiện trên PCB tại Bảng A.1. Phụ lục B trình bày ánh xạ thanh ghi ATmega8L-8P và cấu trúc thư mục mã nguồn tại Bảng B.1. Phụ lục C cung cấp phiếu ghi số liệu đo kiểm thực nghiệm gồm Bảng C.1 và Bảng C.2.
