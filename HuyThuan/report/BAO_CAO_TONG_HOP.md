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

---

# CHƯƠNG 2: TỔNG QUAN VÀ CƠ SỞ LÝ THUYẾT

Chương này trình bày cơ sở lý thuyết và tổng quan linh kiện của hệ thống điều khiển tốc độ động cơ điện một chiều (DC) chổi than. Hệ thống dùng vi điều khiển ATmega8L-8P và IC cầu H DRV8872DDA. Nội dung gồm nguyên lý điều chế độ rộng xung (PWM) kết hợp mạch cầu H và cơ sở đo tốc độ bằng Encoder quang hai kênh. Chương cũng trình bày lọc số trung bình trượt hàm mũ (EMA), kiến trúc ngoại vi của ATmega8L-8P và hai giao thức truyền thông nối tiếp TWI/I2C, UART. Cuối chương là bảng tổng hợp thông số kỹ thuật của các linh kiện chính.

## 2.1 Nguyên lý điều khiển động cơ DC bằng PWM và mạch cầu H

### 2.1.1 Nguyên lý điều chỉnh điện áp trung bình bằng PWM

Tốc độ không tải và mô-men của động cơ DC chổi than phụ thuộc trực tiếp vào điện áp đặt lên hai đầu phần ứng. Phương pháp PWM đóng cắt nguồn cấp một chiều $U_{\text{nguồn}}$ theo chu kỳ cố định $T_{\text{PWM}}$ và thay đổi tỷ lệ thời gian dẫn $t_{\text{on}}$ trong mỗi chu kỳ. Cách điều chỉnh này tránh tiêu tán công suất lớn dưới dạng nhiệt như bộ hạ áp tuyến tính. Độ tự cảm phần ứng $L_a$ và quán tính cơ học của rô-to tạo vai trò bộ lọc thông thấp tự nhiên. Nhờ đó, dòng điện và tốc độ động cơ đáp ứng theo giá trị điện áp trung bình thay vì dao động theo từng xung vuông `[cần nguồn: giáo trình truyền động điện hoặc tài liệu ứng dụng điều khiển tốc độ động cơ DC bằng PWM]`.

Gọi $D = t_{\text{on}} / T_{\text{PWM}}$ là chu kỳ nhiệm vụ (*duty cycle*, $0 \le D \le 1$). Trong mô hình lý tưởng (bỏ qua điện áp rơi trên khóa bán dẫn và giả thiết dòng phần ứng liên tục), công thức (2.1) xác định điện áp phần ứng trung bình $U_{\text{tb}}$ đặt lên động cơ:

$$U_{\text{tb}} = D \cdot U_{\text{nguồn}} \tag{2.1}$$

Trong đó $U_{\text{tb}}$ là điện áp trung bình cấp cho phần ứng động cơ (V). $D$ là chu kỳ nhiệm vụ không thứ nguyên, $0 \le D \le 1$. $U_{\text{nguồn}}$ là điện áp nguồn cấp cho tầng công suất cầu H (V), tương ứng ký hiệu $V_M$ trong tài liệu kỹ thuật DRV8872 `[2]`. Trong thực tế, điện áp hiệu dụng trên cuộn dây phần ứng nhỏ hơn giá trị lý thuyết do sụt áp dẫn thuận $I_a \cdot R_{\text{DS(on)}}$ của các khóa MOSFET trong cầu H.

Tần số sóng mang PWM $f_{\text{PWM}} = 1 / T_{\text{PWM}}$ cần cân bằng hai yêu cầu trái ngược. Nếu tần số quá thấp, độ gợn dòng phần ứng tăng và gây rung mô-men. Dải tần 20 Hz đến 20 kHz nằm trong ngưỡng nghe của tai người, nên cuộn dây và lá thép động cơ có thể phát tiếng rít khó chịu. Ngược lại, tần số quá cao làm tổn hao chuyển mạch trên khóa bán dẫn và nhiễu điện từ (EMI) tăng theo tần số `[cần nguồn: tài liệu hướng dẫn lựa chọn tần số PWM cho động cơ DC chổi than]`.

Vi điều khiển ATmega8L-8P chạy ở tần số xung nhịp hệ thống $f_{\text{CPU}} = 8\text{ MHz}$. Bộ hẹn giờ/bộ đếm 16-bit `Timer1` cấu hình ở chế độ Fast PWM 8-bit tạo sóng mang với tần số xác định theo công thức (2.2) `[1]`:

$$f_{\text{PWM}} = \frac{f_{\text{CPU}}}{N \cdot 256} \tag{2.2}$$

Trong đó $f_{\text{CPU}}$ là tần số xung nhịp CPU (Hz). $N$ là hệ số chia tần (*prescaler*) của `Timer1`, không thứ nguyên. Hằng số $256$ ứng với độ phân giải 8-bit gồm $2^8$ mức đếm từ `0` đến `255`. Với $f_{\text{CPU}} = 8\,000\,000\text{ Hz}$ và $N = 1$ (`clk/1`), tần số ngõ ra PWM đạt $f_{\text{PWM}} = 8\,000\,000 / 256 = 31\,250\text{ Hz} = 31,25\text{ kHz}$. Mức tần số này nằm trên ngưỡng nghe khoảng 20 kHz để loại bỏ tiếng rít động cơ. Đồng thời, mức này nằm sâu dưới giới hạn làm việc tối đa 100 kHz của IC cầu H DRV8872DDA `[2]`.

### 2.1.2 Mạch cầu H và bảng chân trị điều khiển IC DRV8872DDA

Động cơ DC chổi than muốn đảo chiều quay phải đảo cực tính điện áp giữa hai đầu phần ứng. Mạch cầu H gồm bốn khóa bán dẫn bố trí thành hai nhánh nửa cầu đối xứng, giải quyết yêu cầu này mà không cần nguồn đôi. Mạch cầu H lắp rời bằng BJT hoặc MOSFET đòi hỏi mạch kích cực cổng phía cao, bảo vệ chống trùng dẫn và cảm biến dòng ngoài. Ngược lại, IC DRV8872DDA của Texas Instruments tích hợp cả bốn MOSFET công suất, mạch điều khiển logic và khối bảo vệ nội tại vào gói SMD HTSOP-8 có đệm tản nhiệt PowerPAD `[2]`.

DRV8872DDA hoạt động trong dải điện áp cấp động cơ $V_M$ từ 6,5 V đến 45 V. IC cho dòng đỉnh tối đa 3,6 A và dòng hiệu dụng liên tục khoảng 2 A RMS theo tài liệu phân phối `[cần xác minh: giá trị dòng liên tục/RMS chính thức trong bảng Recommended Operating Conditions của datasheet SLVSCZ0C]` `[2]`. Hai ngõ vào điều khiển `IN1` và `IN2` đều tích hợp điện trở kéo xuống nội, bảo đảm cầu H ở trạng thái an toàn khi chân vi điều khiển chưa khởi tạo hoặc ở trạng thái trở kháng cao. Bảng 2.1 tổng hợp bảng chân trị điều khiển của IC DRV8872DDA trích từ datasheet `SLVSCZ0C` `[2]`.

*Bảng 2.1: Bảng chân trị điều khiển mạch cầu H DRV8872DDA [2]*

| `IN1` | `IN2` | `OUT1` | `OUT2` | Chế độ hoạt động / Trạng thái cầu H |
| :---: | :---: | :---: | :---: | :--- |
| 0 | 0 | High-Z | High-Z | Thả trôi (*Coast*); vào chế độ ngủ công suất thấp (*Sleep*) sau 1 ms |
| 0 | 1 | L | H | Quay ngược (*Reverse*); dòng đi từ `OUT2` sang `OUT1` |
| 1 | 0 | H | L | Quay thuận (*Forward*); dòng đi từ `OUT1` sang `OUT2` |
| 1 | 1 | L | L | Phanh động năng (*Brake* / *slow decay*); dòng tuần hoàn qua MOSFET nhánh thấp |

Khi điều khiển tốc độ bằng tín hiệu PWM, có hai cách phối hợp trạng thái tắt xung giữa các chu kỳ dẫn (*decay mode*):

- **PWM kết hợp thả trôi (*Fast decay / Coast*):** Khi quay thuận, `IN1` nhận tín hiệu PWM còn `IN2` giữ ở mức thấp `0`. Trong khoảng $t_{\text{on}}$ (`IN1=1, IN2=0`), dòng điện đi từ nguồn $V_M$ qua động cơ. Trong khoảng $t_{\text{off}}$ (`IN1=0, IN2=0`), cả hai nhánh `OUT1`/`OUT2` chuyển sang trạng thái trở kháng cao High-Z. Dòng tự cảm cuộn dây suy giảm nhanh qua các đi-ốt ký sinh (*body diodes*) trả năng lượng về nguồn `[2]`. Cách điều khiển này giảm tổn hao dẫn lặp lại và giúp động cơ quay trôi tự nhiên khi chu kỳ nhiệm vụ bằng 0%.
- **PWM kết hợp phanh động năng (*Slow decay / Brake*):** Khi quay thuận, một ngõ giữ ở mức cao `1` và ngõ còn lại đảo PWM giữa `1` và `0`. Mạch luân phiên giữa trạng thái dẫn `1`/`0` hoặc `0`/`1` và trạng thái phanh `1`/`1`. Trong trạng thái phanh, hai MOSFET nhánh thấp nối tắt hai đầu phần ứng. Dòng điện tự cảm khi đó tuần hoàn chậm qua mạch vòng trở kháng thấp. Phương pháp này giảm độ gợn dòng và giữ tuyến tính tốc độ ở tải nhẹ tốt hơn. Tuy nhiên, khóa nhánh thấp nóng hơn và rô-to bị ghì hãm khi giảm nhanh chu kỳ nhiệm vụ.

Đề tài cấp PWM trực tiếp vào `IN1` hoặc `IN2` trên chân `OC1A`/`OC1B` và giữ ngõ còn lại ở mức `0`. Cấu hình này phù hợp với điều khiển vòng hở có tăng/giảm tốc mượt và chọn *Coast* khi tắt xung. Khi đặt chu kỳ nhiệm vụ về 0%, cả hai ngõ đều bằng `0`, trục động cơ thả trôi an toàn và tránh xung hãm đột ngột. Nếu giữ `IN1 = IN2 = 0` lâu hơn 1 ms, DRV8872DDA tự chuyển sang chế độ ngủ công suất thấp giúp giảm dòng tĩnh `[2]`.

Ngoài chức năng điều khiển cầu H, DRV8872DDA cung cấp chân báo lỗi hở máng `nFAULT`, ký hiệu `~FAULT` trong báo cáo, tích cực ở mức thấp. Do cấu trúc hở máng không có nguồn kéo lên bên trong, mạch ngoài bắt buộc bố trí điện trở kéo lên lên nguồn logic 5 V. Điện trở này giúp vi điều khiển đọc ổn định mức cao khi bình thường và mức thấp khi xảy ra sự cố `[2]`. Bảng 2.2 tổng hợp ba cơ chế bảo vệ phần cứng chính.

*Bảng 2.2: Cơ chế bảo vệ phần cứng tích hợp trên IC cầu H DRV8872DDA [2]*

| Cơ chế bảo vệ | Điều kiện kích hoạt | Phản ứng của cầu H và chân `nFAULT` | Cơ chế phục hồi |
| :--- | :--- | :--- | :--- |
| Khóa sụt áp (**UVLO**) | $V_M < V_{\text{UVLO}}$ | Tắt toàn bộ cầu H; kéo `nFAULT` xuống mức thấp (`LOW`) | Tự phục hồi khi $V_M$ vượt ngưỡng $V_{\text{UVLO}}$ |
| Bảo vệ quá dòng (**OCP**) | $I_{\text{OUT}} > I_{\text{OCP}}$ kéo dài hơn $t_{\text{OCP}}$ ($I_{\text{OCP}} \approx 4,5\text{ A}$ typ.) | Ngắt cầu H bảo vệ MOSFET; kéo `nFAULT` xuống `LOW` | Tự thử khởi động lại sau $t_{\text{RETRY}} \approx 3\text{ ms}$ |
| Bảo vệ quá nhiệt (**TSD**) | Nhiệt độ mối nối $T_J > T_{\text{SD}}$ ($T_{\text{SD}} \approx 150\,^\circ\text{C}$ typ.) | Tắt cầu H; kéo `nFAULT` xuống `LOW` | Tự phục hồi khi $T_J < T_{\text{SD}} - T_{\text{HYS}}$ |

Giá trị chính xác của các ngưỡng UVLO, OCP và TSD cùng các thời gian trễ liên quan cần xác minh trong bảng Electrical Characteristics của datasheet SLVSCZ0C `[cần xác minh: các ngưỡng UVLO, OCP, TSD và T_HYS trong bảng Electrical Characteristics của SLVSCZ0C]`.

Việc kết hợp chân `nFAULT` với logic chốt lỗi trong phần mềm cho phép hệ thống khóa ngõ ra PWM ngay lập tức khi có lỗi. Hệ thống chỉ mở lại ngõ ra sau khi người vận hành xác nhận đã khắc phục lỗi. Cách làm này bổ sung cơ chế bảo vệ ngoài tính năng tự thử lại của IC. Hình 2.1 minh họa mối liên kết giữa các ngoại vi điều khiển trên ATmega8L-8P và IC cầu H DRV8872DDA.

![Sơ đồ khối ngoại vi liên quan trên vi điều khiển ATmega8L-8P và IC cầu H DRV8872DDA](figures/fig_00_mcu_hbridge_block.png)

*Hình 2.1: Sơ đồ khối ngoại vi liên quan trên vi điều khiển ATmega8L-8P và IC cầu H DRV8872DDA.*

Sơ đồ cho thấy `Timer1` xuất PWM trên `OC1A`/`PB1` và `OC1B`/`PB2` tới `IN1`/`IN2` của DRV8872DDA. `INT0`/`PD2` nhận cạnh lên Encoder với `PD3` đọc chiều quay, `PD4` giám sát `nFAULT` qua điện trở kéo lên 5 V, còn `ADC0`/`PC0` đọc biến trở điều tốc, `TWI` giao tiếp LCD và `USART` phục vụ giao diện dòng lệnh.

## 2.2 Nguyên lý đo tốc độ bằng Encoder quang 2 kênh và lọc số EMA

### 2.2.1 Cấu tạo tín hiệu Encoder quang tăng dần và phép đo tốc độ RPM

Bộ mã hóa vòng quay quang học tăng dần (*incremental optical rotary encoder*) gồm đĩa mã có các rãnh sáng–tối phân bố đều trên chu vi. Hai cặp phát–thu quang điện đặt lệch nhau về mặt cơ học tạo ra hai chuỗi xung vuông kênh `A` và kênh `B` lệch pha nhau $90^\circ$ điện (*quadrature signals*) `[cần nguồn: tài liệu kỹ thuật cảm biến Encoder quang tăng dần]`. Số rãnh trên một vòng quay quyết định độ phân giải cơ bản **PPR** (*Pulses Per Revolution*, đơn vị: xung/vòng).

Góc lệch pha $90^\circ$ làm thứ tự xuất hiện sườn xung giữa kênh `A` và kênh `B` xác định trực tiếp chiều quay trục động cơ. Khi quay theo một chiều, tại cạnh lên kênh `A`, kênh `B` có mức logic thấp hoặc cao tùy quy ước lắp đặt. Khi quay ngược lại, tại cạnh lên kênh `A`, trạng thái logic của kênh `B` đảo ngược.

Phương pháp đo tần số xung trong cửa sổ thời gian cố định *M-method* đếm tổng số xung $N_{\text{xung}}$ thu được trong chu kỳ lấy mẫu $T_s$, đơn vị ms. Công thức (2.3) xác định tốc độ quay theo vòng/phút (RPM):

$$\text{RPM} = \frac{N_{\text{xung}} \cdot 60\,000}{\text{PPR} \cdot T_s} \tag{2.3}$$

Trong đó $N_{\text{xung}}$ là số xung có dấu đếm được trong một chu kỳ lấy mẫu (xung). $\text{PPR}$ là số xung trên một vòng quay của Encoder (xung/vòng), tương ứng hằng số `ENCODER_PPR`. $T_s$ là chu kỳ lấy mẫu đo tốc độ (ms), tương ứng hằng số `ENCODER_SAMPLE_MS`. Hệ số $60\,000$ quy đổi từ mili-giây sang phút, vì $1\text{ phút} = 60\,000\text{ ms}$. Kiểm tra thứ nguyên cho thấy $\frac{[\text{xung}] \cdot [\text{ms/phút}]}{[\text{xung/vòng}] \cdot [\text{ms}]} = [\text{vòng/phút}]$, hoàn toàn nhất quán.

Lựa chọn $T_s$ luôn có sự đánh đổi giữa độ phân giải và độ trễ cập nhật. Khi $T_s$ lớn hơn, sai số lượng tử hóa $\pm 1$ xung gây sai lệch RPM nhỏ hơn. Đổi lại, thời gian đáp ứng hiển thị và điều khiển chậm hơn. Với cấu hình mặc định trong `config.h` gồm $T_s = 200\text{ ms}$ và $\text{PPR} = 330\text{ xung/vòng}$, cần hiệu chỉnh theo động cơ lắp thực tế. Độ phân giải tối thiểu ứng với $N_{\text{xung}} = 1$ xung đạt $60\,000 / (330 \times 200) \approx 0,91\text{ vòng/phút}$. Hệ thống cập nhật giá trị tốc độ 5 lần mỗi giây.

### 2.2.2 So sánh giải mã 1× cạnh lên kênh A và giải mã vuông pha 4×

Từ hai chuỗi xung kênh `A` và kênh `B` lệch pha $90^\circ$, bộ giải mã có thể khai thác theo ba chế độ. Chế độ **1×** chỉ bắt một loại sườn trên một kênh. Chế độ **2×** bắt cả cạnh lên và cạnh xuống trên một kênh. Chế độ **4× quadrature** bắt đồng thời cả hai cạnh trên cả hai kênh `A` và `B`. Bảng 2.3 đối chiếu hai phương án thường gặp nhất là giải mã **1×** và giải mã **4×**; firmware hiện tại của đề tài áp dụng giải mã 1×.

*Bảng 2.3: So sánh giải mã Encoder 1× cạnh lên kênh A và giải mã vuông pha 4×*

| Tiêu chí so sánh | Giải mã 1× (Cạnh lên `A`, đọc mức `B`) — *Đề tài áp dụng* | Giải mã 4× (Cả hai cạnh `A` và `B`) |
| :--- | :--- | :--- |
| Ngoại vi ngắt cần dùng trên ATmega8L | 1 ngắt ngoài (`INT0` trên `PD2`) + 1 chân GPIO thường (`PD3`) `[1]` | 2 ngắt ngoài (`INT0` trên `PD2` và `INT1` trên `PD3`) cấu hình đổi trạng thái (`any logical change`) `[1]` |
| Số xung đếm trên 1 vòng quay | $1 \times \text{PPR}$ | $4 \times \text{PPR}$ |
| Độ phân giải RPM với $T_s = 200\text{ ms}$, $\text{PPR} = 330$ *(tính toán lý thuyết)* | $\approx 0,91\text{ vòng/phút}$ | $\approx 0,23\text{ vòng/phút}$ |
| Tải CPU do trình phục vụ ngắt (ISR) | Thấp (1 ngắt/chu kỳ xung) | Cao gấp 4 lần (4 ngắt/chu kỳ xung) |
| Khả năng lọc nhiễu rung tại ranh giới sườn | Nhạy hơn nếu kênh `A` nhiễu đúng sườn lên | Có thể dùng bảng chuyển trạng thái 4-bit loại bỏ chuyển đổi bất hợp lệ |

Trong mã nguồn hiện tại, `ENC_A_PIN` (`PD2`) nối vào ngắt ngoài `INT0` cấu hình bắt cạnh lên. Trong trình phục vụ ngắt `ISR(INT0_vect)`, vi điều khiển chỉ đọc mức logic của `ENC_B_PIN` (`PD3`) để tăng hoặc giảm bộ đếm `enc_ticks`. Phần cứng có thể kết nối `PD3` với chân vật lý `INT1`, nhưng firmware này không kích hoạt `INT1` và không thực hiện giải mã 4× quadrature. Cách làm 1× giúp giảm tải ngắt trên lõi AVR 8 MHz khi động cơ quay nhanh. Hàm đếm nguyên cũng đơn giản hơn, trong khi độ phân giải lý thuyết vẫn dưới 1 vòng/phút với $\text{PPR} = 330$ và $T_s = 200\text{ ms}$. Nếu cần đo chính xác hơn ở vùng tốc độ rất thấp, hệ thống có thể mở rộng sang chế độ 2× hoặc 4× bằng cách kích hoạt thêm `INT1` ở giai đoạn phát triển sau. Hình 2.2 trình bày dạng sóng điều khiển PWM và quan hệ lệch pha $90^\circ$ giữa hai kênh Encoder, làm cơ sở cho việc giải mã chiều quay.

![Dạng sóng PWM điều khiển động cơ DC và xung vuông hai pha A/B từ Encoder quang](figures/fig_00_pwm_encoder_waveforms.png)

*Hình 2.2: Dạng sóng PWM điều khiển động cơ DC và xung vuông hai pha A/B từ Encoder quang.*

Ở tần số 31,25 kHz (chu kỳ 32 µs), hai giá trị chu kỳ nhiệm vụ 30% và 75% tạo điện áp trung bình $U_{\text{tb}}$ lần lượt bằng 0,3 và 0,75 lần $V_M$. Hai kênh Encoder `A` và `B` lệch pha $90^\circ$; cạnh lên kênh `A` mà `ISR(INT0_vect)` lấy mẫu mức kênh `B` phân biệt chiều quay nhờ đảo trạng thái `B` giữa hai chiều.

### 2.2.3 Nguyên lý lọc số trung bình trượt hàm mũ (EMA) bằng dịch bit

Tín hiệu điện áp từ biến trở điều tốc đưa vào bộ chuyển đổi tương tự – số (ADC) thường chịu nhiễu nguồn và nhiễu chuyển mạch từ tầng cầu H. Nhiễu này làm giá trị số dao động nhỏ quanh điểm đặt ngay cả khi người dùng không xoay núm. Lọc trung bình trượt cửa sổ cần nhiều bộ nhớ đệm, còn tính toán dấu phẩy động tiêu tốn tài nguyên trên MCU 8-bit. Đề tài sử dụng bộ lọc số trung bình trượt hàm mũ (EMA) thực thi hoàn toàn bằng phép tính số nguyên dịch bit `[cần nguồn: tài liệu xử lý tín hiệu số về bộ lọc IIR bậc một / EMA số nguyên]`.

Công thức (2.4) viết phương trình sai phân của bộ lọc EMA dạng dịch bit:

$$y[k] = y[k-1] + \frac{x[k] - y[k-1]}{2^s} \tag{2.4}$$

Trong đó $x[k]$ là mẫu ADC thô ở lần lấy mẫu thứ $k$, với $0 \le x[k] \le 1023$ và đơn vị LSb. $y[k]$ và $y[k-1]$ lần lượt là giá trị sau lọc ở bước hiện tại và bước trước, cùng đơn vị LSb. $s$ là hệ số dịch bit nguyên dương, không thứ nguyên, tương ứng hằng số `POT_SMOOTH_SHIFT` trong `config.h`. Biến đổi công thức (2.4) về dạng lọc thông thấp IIR bậc một $y[k] = (1 - \alpha)\,y[k-1] + \alpha\,x[k]$ cho thấy hệ số trọng số tương đương là $\alpha = 2^{-s}$.

Khi chọn $s = 2$, tức `POT_SMOOTH_SHIFT = 2`, hệ số làm mịn là $\alpha = 1/4 = 0,25$. Trình biên dịch chuyển phép chia cho $2^s = 4$ thành phép dịch phải số học 2 bit. Giải pháp này chỉ cần lưu một biến trạng thái $y[k-1]$ và triệt tiêu hiệu quả các xung nhiễu tức thời. Độ trễ đáp ứng vẫn hợp lý khi người vận hành thay đổi biến trở. Ở phép tính số nguyên, phần dư khi chia cho $2^s$ có thể làm giá trị lọc dừng lệch tối đa $(2^s - 1)$ đơn vị LSb so với $x[k]$. Trong hệ thống này, `motor_control.cpp` định nghĩa vùng chết biến trở `POT_DEADBAND_PCT` bằng 2%; vùng chết này giúp che khuất sai số làm tròn nhỏ ở gần ngưỡng 0%.

## 2.3 Kiến trúc vi điều khiển ATmega8L-8P

ATmega8L-8P là vi điều khiển 8-bit họ AVR của Atmel, nay thuộc Microchip Technology. Chip hoạt động theo kiến trúc tập lệnh rút gọn (RISC) với kiến trúc Harvard tách riêng bus lệnh và bus dữ liệu `[1]`. Lõi AVR tích hợp 130 lệnh, trong đó đa số lệnh thực thi trong một chu kỳ xung nhịp kết hợp 32 thanh ghi làm việc đa dụng 8-bit `[1]`.

Phiên bản tiêu chuẩn ATmega8 chỉ định hoạt động ở $4,5\text{–}5,5\text{ V}$ với xung nhịp $0\text{–}16\text{ MHz}$. Hậu tố **`L`** trên **ATmega8L-8P** chỉ phiên bản điện áp thấp hoạt động ổn định trong dải $V_{CC} = 2,7\text{–}5,5\text{ V}$ và tần số tối đa **8 MHz**. Hậu tố **`P`** chỉ kiểu đóng gói cắm lỗ hai hàng chân PDIP-28, thuận tiện cho lắp ráp, thay thế và gỡ lỗi đồ án `[1]`. Ở mức nguồn logic 5 V của bo mạch, việc giữ đúng giới hạn $f_{\text{CPU}} = 8\text{ MHz}$ bảo đảm vi điều khiển vận hành đúng đặc tả nhà sản xuất.

Tài nguyên bộ nhớ trong của ATmega8L-8P khá hạn chế so với các dòng MCU 32-bit hiện đại `[1]`:

- **Bộ nhớ chương trình Flash (ISP):** **8 KB**, cho phép nạp lại trong mạch qua giao diện ISP. Sau khi trừ bộ nạp khởi động *bootloader* MiniCore, phần khả dụng cho mã ứng dụng là 7680 B.
- **Bộ nhớ dữ liệu tĩnh SRAM:** **1 KB**, tức 1024 B, dùng chung cho biến toàn cục, vùng đệm giao tiếp và ngăn xếp *stack* gọi hàm/ngắt.
- **Bộ nhớ bất biến EEPROM:** **512 B**, hỗ trợ lưu thông số cấu hình khi mất nguồn.

Giới hạn 7680 B Flash ứng dụng và 1024 B SRAM chi phối trực tiếp thiết kế phần mềm ở Chương 3. Firmware phải dùng kiểu số nguyên và tránh đối tượng cấp phát động `String`. Mã nguồn cũng tránh thư viện dấu phẩy động `float`/`double`, đưa chuỗi hằng vào Flash và viết trình điều khiển ngoại vi ở mức thanh ghi thay vì dùng thư viện Arduino nặng nề.

ATmega8L-8P cung cấp **23 chân I/O** lập trình được trong kiểu gói PDIP-28, đủ đáp ứng bài toán điều khiển và giám sát động cơ DC `[1]`:

- **Hệ thống bộ hẹn giờ/bộ đếm:** Hai bộ 8-bit `Timer0`, `Timer2` và một bộ 16-bit `Timer1` hỗ trợ prescaler, so sánh đầu ra và bắt xung, cung cấp tổng cộng 3 kênh PWM phần cứng. Đề tài dùng `Timer1` với hai kênh `OC1A` trên `PB1` và `OC1B` trên `PB2` ở chế độ Fast PWM 8-bit. Hai kênh xuất cặp tín hiệu kích đồng bộ, cùng tần số 31,25 kHz cho `IN1`/`IN2` của DRV8872DDA.
- **Bộ chuyển đổi tương tự – số (ADC):** Phiên bản PDIP-28 hỗ trợ **6 kênh ADC 10-bit**; bản TQFP/QFN có 8 kênh `[1]`. Kênh `ADC0` (`PC0`) với điện áp tham chiếu `AVcc` đọc vị trí biến trở điều tốc trong dải 0–1023 LSb. Datasheet ATmega8L `[1]` khuyến nghị chọn prescaler để xung nhịp ADC nằm trong dải $50\text{–}200\text{ kHz}$ khi cần độ chính xác 10-bit. Với $f_{\text{CPU}} = 8\text{ MHz}$ và bộ chia `clk/128`, tần số ADC đạt $62,5\text{ kHz}$, đúng trong dải khuyến nghị.
- **Ngắt ngoài:** Hai chân ngắt ngoài chuyên dụng là `INT0` trên `PD2` và `INT1` trên `PD3`, cho phép cấu hình kích hoạt theo mức thấp, đổi trạng thái logic, cạnh xuống hoặc cạnh lên `[1]`. Đề tài dùng `INT0` ở chế độ cạnh lên để đếm xung Encoder tức thời, không bỏ sót xung khi vòng lặp chính cập nhật LCD hoặc UART.
- **Ngoại vi giao tiếp nối tiếp:** Chip tích hợp sẵn bộ **USART** và giao diện **TWI** tương thích chuẩn I2C `[1]`. Lưu ý ATmega8L chỉ có một bộ USART lập trình được, không đánh số `USART0` như trên ATmega328P. Chip còn có giao diện nối tiếp đồng bộ **SPI** dùng nạp chương trình ISP, Watchdog Timer, bộ so sánh tương tự và 5 chế độ tiết kiệm năng lượng.

## 2.4 Các giao thức truyền thông nối tiếp

### 2.4.1 Giao tiếp hai dây I2C / TWI (Standard-mode 100 kHz)

I2C (*Inter-Integrated Circuit*) là bus truyền thông nối tiếp đồng bộ hai dây gồm đường dữ liệu `SDA` và đường xung nhịp `SCL`. Cả hai đường đều có cấu trúc máng hở *open-drain* và cần điện trở kéo lên nguồn dương $V_{DD}$ `[12]`. Tài liệu *I2C-bus specification and user manual* `UM10204` Rev. 7.0 phát hành tháng 10/2021 của NXP Semiconductors đổi thuật ngữ *master/slave* thành *controller/target* `[12]`. Trên ATmega8L-8P, ngoại vi tương thích I2C có tên **TWI** (*Two-Wire Interface*) trên hai chân `PC4`/`SDA` và `PC5`/`SCL` `[1]`.

Ở chế độ *Standard-mode* tối đa 100 kHz, controller tạo xung nhịp trên `SCL` và quản lý trình tự `START`, byte địa chỉ 7-bit kèm bit `R/W`, các byte dữ liệu kèm bit `ACK`/`NACK`, và điều kiện `STOP` `[12]`. Trên ATmega8L, công thức (2.5) xác định tần số xung nhịp $f_{\text{SCL}}$ ở chế độ controller `[1]`:

$$f_{\text{SCL}} = \frac{f_{\text{CPU}}}{16 + 2 \cdot \text{TWBR} \cdot 4^{\text{TWPS}}} \tag{2.5}$$

Trong đó $\text{TWBR}$ là giá trị thanh ghi tốc độ bit 8-bit từ 0 đến 255. $\text{TWPS}$ là giá trị 2 bit chọn bộ chia tần trong thanh ghi trạng thái `TWSR`, nhận các giá trị 0, 1, 2, 3 tương ứng hệ số chia 1, 4, 16, 64. Với $f_{\text{CPU}} = 8\,000\,000\text{ Hz}$, `TWBR = 32` và `TWPS = 0` trong `TWSR`, tần số xung nhịp tính theo biểu thức sau:

$$f_{\text{SCL}} = \frac{8\,000\,000}{16 + 2 \cdot 32 \cdot 4^0} = \frac{8\,000\,000}{80} = 100\,000\text{ Hz} = 100\text{ kHz}$$

Giá trị này khớp đúng tốc độ tối đa *Standard-mode* của bộ mở rộng I/O PCF8574T `[3]`, `[4]` và quy định trong `UM10204` `[12]`.

Do các ngõ ra trên bus có dạng hở máng, điện trở kéo lên $R_p$ gắn trên `SDA` và `SCL` phải nằm trong khoảng giới hạn. Giới hạn dưới bảo đảm ngõ ra thiết bị kéo được điện áp xuống mức thấp hợp lệ $V_{OL(\max)}$ mà không vượt quá dòng kéo $I_{OL}$. Giới hạn trên bảo đảm thời gian sườn lên $t_r$ không vượt quy chuẩn khi nạp điện dung ký sinh của bus $C_b$. Mục 7.1 của NXP `UM10204` Rev. 7.0 `[12]` xác định hai biên này theo công thức (2.6):

$$R_{p(\min)} = \frac{V_{DD(\max)} - V_{OL(\max)}}{I_{OL}}, \qquad R_{p(\max)} = \frac{t_r}{0,8473 \cdot C_b} \tag{2.6}$$

Trong đó $V_{DD(\max)}$ là điện áp nguồn kéo lên lớn nhất (V). $V_{OL(\max)}$ là ngưỡng điện áp mức thấp tối đa (V). $I_{OL}$ là dòng kéo xuống định mức (A). $t_r$ là thời gian sườn lên tối đa của tín hiệu (s). $C_b$ là tổng điện dung ký sinh của đường bus, gồm đường mạch PCB và tụ ngõ vào các IC (F). Theo `UM10204` `[12]` cho *Standard-mode* 100 kHz, các thông số chuẩn là $V_{OL(\max)} = 0,4\text{ V}$, $I_{OL(\min)} = 3\text{ mA}$, $t_{r(\max)} = 1000\text{ ns}$ và $C_{b(\max)} = 400\text{ pF}$.

Thay số tại nguồn logic $V_{DD} = 5\text{ V}$ thu được $R_{p(\min)} = (5 - 0,4) / 0,003 \approx 1,53\text{ k}\Omega$. Với tải điện dung kịch trần $C_b = 400\text{ pF}$, giới hạn trên là $R_{p(\max)} = 1000 \times 10^{-9} / (0,8473 \times 400 \times 10^{-12}) \approx 2,95\text{ k}\Omega$. Trong thực tế bo mạch ngắn chỉ nối một thiết bị PCF8574T nên điện dung bus thường nhỏ hơn nhiều. Ví dụ, $C_b \le 100\text{ pF}$ tương ứng $R_{p(\max)} \approx 11,8\text{ k}\Omega$, còn $C_b \le 250\text{ pF}$ tương ứng $R_{p(\max)} \approx 4,72\text{ k}\Omega$. Do đó cặp điện trở kéo lên phổ biến $4,7\text{ k}\Omega$ đảm bảo an toàn sườn lên khi $C_b \le 250\text{ pF}$ và giảm dòng tiêu thụ tĩnh so với $1,5\text{–}2,2\text{ k}\Omega$ `[12]`.

Ngoài ra, khi điều khiển TWI ở mức thanh ghi trực tiếp trên ATmega8L, việc chờ cờ hoàn thành `TWINT` vô điều kiện có thể làm vi điều khiển bị treo vĩnh viễn. Sự cố có thể xảy ra khi bus I2C tuột dây, chập `SDA`/`SCL` hoặc mất nguồn LCD. Do đó firmware cần kèm biến đếm thoát vòng chờ *timeout* khi thao tác trên thanh ghi `TWCR`.

### 2.4.2 Giao tiếp nối tiếp không đồng bộ UART qua ngoại vi USART

Ngoại vi **USART** (*Universal Synchronous and Asynchronous Receiver-Transmitter*) của ATmega8L-8P hỗ trợ truyền thông đồng bộ lẫn không đồng bộ. Hai chân truyền nhận là `PD0`/`RXD` và `PD1`/`TXD` `[1]`. Đề tài khai thác chế độ không đồng bộ **UART** để thiết lập giao diện dòng lệnh giám sát và điều khiển *UART CLI*. Giao diện này kết nối máy tính qua bộ chuyển USB-UART.

Trong chế độ không đồng bộ, bên phát và bên thu không dùng chung đường xung nhịp. Hai bên thống nhất trước tốc độ bit *baud rate* cùng định dạng khung truyền. Cấu hình **9600 bps, 8N1** gồm 1 bit khởi đầu mức thấp, 8 bit dữ liệu truyền bit thấp trước *LSB first*, không có bit chẵn lẻ và 1 bit dừng mức cao. Mỗi ký tự truyền đi tổng cộng 10 bit, tương đương thông lượng tối đa 960 ký tự/giây `[1]`.

Ở chế độ tốc độ thường (`U2X = 0`), bộ tạo xung baud lấy mẫu mỗi bit dữ liệu 16 lần. Theo datasheet ATmega8/ATmega8L `[1]`, tốc độ Baud liên hệ với giá trị thanh ghi 12-bit `UBRR` trong cặp `UBRRH`/`UBRRL` theo công thức (2.7):

$$\text{BAUD} = \frac{f_{\text{CPU}}}{16 \cdot (\text{UBRR} + 1)} \quad \Longleftrightarrow \quad \text{UBRR} = \frac{f_{\text{CPU}}}{16 \cdot \text{BAUD}} - 1 \tag{2.7}$$

Trong đó $f_{\text{CPU}}$ là tần số xung nhịp hệ thống (Hz). $\text{BAUD}$ là tốc độ truyền mong muốn (bps). $\text{UBRR}$ là số nguyên không âm nạp vào cặp thanh ghi `UBRRH`/`UBRRL`. Với $f_{\text{CPU}} = 8\,000\,000\text{ Hz}$ và $\text{BAUD} = 9600\text{ bps}$, giá trị tính toán lý thuyết là $\text{UBRR} = 8\,000\,000 / (16 \times 9600) - 1 \approx 51,08$. Làm tròn xuống số nguyên gần nhất thu được `UBRRH = 0`, `UBRRL = 51`.

Tốc độ Baud thực tế trên đường truyền bằng $8\,000\,000 / (16 \times 52) \approx 9615,38\text{ bps}$. Sai số tương đối là $(9615,38 - 9600) / 9600 \times 100\% \approx +0,16\%$. Sai số này rất nhỏ so với giới hạn chịu sai lệch xung nhịp của khung UART 8N1. Vì vậy truyền nhận ổn định giữa vi điều khiển và máy tính khi dùng dao động ổn định `[1]`.

## 2.5 Tổng quan các linh kiện chính của hệ thống

Hệ thống phần cứng gồm bảy nhóm linh kiện tích cực và hiển thị cốt lõi. Nhóm này gồm vi điều khiển ATmega8L-8P, IC cầu H DRV8872DDA, IC mở rộng I/O PCF8574T qua I2C và màn hình LCD ký tự 16×2 WC1602A. Các linh kiện còn lại là IC ổn áp tuyến tính LM7805, đi-ốt Schottky SS34 và transistor NPN SS8050. Màn hình WC1602A dùng bộ điều khiển tương thích HD44780U. Bảng 2.4 tổng hợp thông số kỹ thuật đã kiểm chứng theo datasheet nhà sản xuất cùng các điểm cần lưu ý trong thiết kế.

*Bảng 2.4: Tổng hợp thông số kỹ thuật và lưu ý thiết kế các linh kiện chính*

| Linh kiện | Chức năng chính | Thông số kỹ thuật đã kiểm chứng | Kiểu đóng gói / Lưu ý thiết kế | Nguồn |
| :--- | :--- | :--- | :--- | :--- |
| **ATmega8L-8P** *(Microchip / Atmel)* | Vi điều khiển trung tâm | AVR RISC 8-bit; 8 KB Flash, 1 KB SRAM, 512 B EEPROM; $V_{CC} = 2,7\text{–}5,5\text{ V}$; $f_{\max} = 8\text{ MHz}$; 23 chân I/O; 6 kênh ADC 10-bit; Timer1 16-bit; USART, TWI, SPI, `INT0`/`INT1`. | PDIP-28; giới hạn xung nhịp tối đa 8 MHz đối với biến thể `L`. | `[1]` |
| **DRV8872DDA** *(Texas Instruments)* | IC cầu H điều khiển động cơ DC | $V_M = 6,5\text{–}45\text{ V}$; dòng đỉnh 3,6 A, liên tục ~2 A RMS; PWM đến 100 kHz; chân báo lỗi `nFAULT` hở máng active-LOW; tích hợp UVLO, OCP, TSD. | HTSOP-8 có PowerPAD; bắt buộc hàn đệm tản nhiệt xuống vùng đồng GND kèm via tản nhiệt. | `[2]` |
| **PCF8574T** *(NXP / TI)* | Mở rộng 8-bit I/O I2C cho LCD | I2C Standard-mode tối đa 100 kHz; $V_{DD} = 2,5\text{–}6,0\text{ V}$; dòng kéo xuống tối đa 25 mA/chân (80 mA toàn gói); địa chỉ 7-bit `0x20`–`0x27` (`0x20` khi `A2=A1=A0=0`). | SO16 / SOIC-16W (pitch 1,27 mm); lưu ý khác biệt tiền tố địa chỉ với bản `PCF8574A` (`0x38`–`0x3F`). | `[3]`, `[4]` |
| **LM7805** *(TI / onsemi)* | Ổn áp tuyến tính nguồn logic +5 V | Ngõ ra +5 V ($4,8\text{–}5,2\text{ V}$ @ $25\,^\circ\text{C}$); $V_{IN(\max)} = 35\text{ V}$; sụt áp rơi $V_{\text{dropout}} \approx 2,0\text{ V}$ typ. (@ $I_O = 1\text{ A}$); dòng tối đa 1,5 A (TI) / 1,0 A tối thiểu (onsemi); tích hợp bảo vệ quá nhiệt và ngắn mạch. | TO-220; cần $V_{IN} \ge 7\text{ V}$; đặt tụ $C_{IN} \ge 0,33\,\mu\text{F}$ và $C_O \approx 0,1\,\mu\text{F}$; chọn biên an toàn dòng tải $\le 1,0\text{ A}$. | `[5]`, `[6]` |
| **WC1602A / HD44780U** *(Hitachi / Winstar)* | Hiển thị thông số tại chỗ (16×2 ký tự) | $V_{DD} = 5,0\text{ V}$ typ. ($4,5\text{–}5,5\text{ V}$); $I_{DD} = 1,2\text{ mA}$ typ.; giao tiếp 4-bit (lệnh `0x28`, `0x0C`, `0x06`, `0x01`); địa chỉ DDRAM dòng 1 `0x80`, dòng 2 `0xC0`. | Module tham chiếu WH1602A (ST7066U tương thích HD44780U); `[cần xác minh: datasheet riêng WC1602A cho thông số dòng/áp đèn nền LED]`. | `[7]`, `[8]` |
| **SS34** *(Diode Schottky)* | Bảo vệ ngược cực / dập điện áp rơi thấp | $V_{RRM} = 40\text{ V}$; $V_{RMS} = 28\text{ V}$; $I_{F(AV)} = 3,0\text{ A}$; $I_{FSM} = 80\text{–}100\text{ A}$ (8,3 ms); $V_F \le 0,50\text{ V}$ (@ $3,0\text{ A}, 25\,^\circ\text{C}$, Vishay/onsemi; bản thương mại SMA thường $0,50\text{–}0,55\text{ V}$). | **Lưu ý gói:** PCB dùng footprint `D_SMA` (DO-214AC) trong khi Vishay `88751` đóng gói SMC (DO-214AB); `[cần xác minh: hãng sản xuất thực tế lắp trên mạch]`. | `[9]`, `[10]` |
| **SS8050** *(Transistor NPN)* | Khóa đóng cắt phía thấp (điều khiển đèn nền LCD) | $V_{CEO} = 25\text{ V}$; $V_{CBO} = 40\text{ V}$; $V_{EBO} = 5\text{ V}$; $I_C = 1,5\text{ A}$; $P_C = 300\text{ mW}$; $f_T = 100\text{ MHz}$ typ.; $V_{CE(\text{sat})} \le 0,5\text{ V}$ (@ $I_C = 500\text{ mA}, I_B = 50\text{ mA}$); $h_{FE}$ nhóm L/H/J từ 120–400. | SOT-23 (mã in thường gặp `Y1`, thứ tự chân 1-B, 2-E, 3-C); `[cần xác minh: nhà sản xuất và datasheet chính thức lắp trên mạch]`. | `[11]` |

Tóm lại, bảy nhóm linh kiện trong Bảng 2.4 đáp ứng đủ chức năng điều khiển, giám sát, hiển thị và bảo vệ. Phần cứng vẫn gọn trên mạch in hai lớp. Dưới đây là ba ràng buộc kỹ thuật cần lưu ý khi chuyển sang thiết kế mạch nguyên lý và PCB ở Chương 3.

**Thứ nhất, tổn hao nhiệt và biên an toàn dòng của IC ổn áp `LM7805`.** LM7805 là bộ ổn áp tuyến tính, nên phần chênh lệch điện áp giữa ngõ vào và ngõ ra chuyển hóa hoàn toàn thành nhiệt năng theo công thức (2.8) `[5]`, `[6]`:

$$P_d = (V_{in} - V_{out}) \cdot I_{\text{load}} \approx (V_{in} - 5) \cdot I_{\text{load}} \tag{2.8}$$

Trong đó $P_d$ là công suất nhiệt tiêu tán trên `LM7805` (W). $V_{in}$ là điện áp nguồn cấp vào chân `IN` sau mạch chỉnh lưu và chống ngược cực (V). $V_{out} = 5\text{ V}$ là điện áp ngõ ra ổn áp (V). $I_{\text{load}}$ là tổng dòng tiêu thụ trên nhánh logic 5 V (A). Tài liệu TI công bố giới hạn dòng 1,5 A khi đủ tản nhiệt `[5]`, còn onsemi chỉ đảm bảo mức tối thiểu 1,0 A `[6]`. Vì vậy, thiết kế nên giữ biên an toàn dòng tải nhánh 5 V không vượt quá 1,0 A khi chưa cố định nhà sản xuất. Báo cáo chưa thay số cụ thể do thiếu điện áp đầu vào và tổng dòng tải đo thực tế, nên chưa thể kết luận có cần cánh tản nhiệt rời hay không `[cần số liệu: giá trị V_in và I_load của nhánh 5 V]`.

**Thứ hai, khác biệt kiểu đóng gói và sụt áp thuận của đi-ốt Schottky `SS34`.** Khi mắc nối tiếp bảo vệ ngược cực, công suất tổn hao dẫn thuận xác định theo công thức (2.9) `[9]`, `[10]`:

$$P_D = V_F \cdot I_{\text{load}} \tag{2.9}$$

Trong đó $V_F$ là điện áp rơi thuận của đi-ốt, đơn vị V. $I_{\text{load}}$ là dòng điện trung bình chạy qua đi-ốt, đơn vị A. Đi-ốt Schottky có $V_F \le 0,50\text{–}0,55\text{ V}$, nhỏ hơn nhiều so với khoảng 0,7–1,0 V ở đi-ốt chỉnh lưu silic thông thường. Ưu thế này giúp giảm đáng kể nhiệt phát sinh `[9]`, `[10]`. Tuy nhiên, cần kiểm tra chặt chẽ kiểu đóng gói trước khi đặt linh kiện. Mã `SS34` chính hãng Vishay `88751` dùng gói **SMC** DO-214AB `[9]`. Gói này lớn hơn dấu chân `Diode_SMD:D_SMA` DO-214AC đã bố trí trên file `hardware/hardware.kicad_pcb`. Chỉ các biến thể thương mại đóng gói **SMA** như Panjit `SX34` `[10]` mới lắp vừa trực tiếp footprint hiện tại.

**Thứ ba, giao tiếp 4-bit và điều khiển đèn nền LCD 16×2 qua `PCF8574T` và `SS8050`.** Để tiết kiệm chân vi điều khiển, hệ thống điều khiển module LCD tương thích `HD44780U` ở chế độ 4-bit qua 8 ngõ `P0`–`P7` của `PCF8574T`. Quy trình khởi tạo chuẩn của `HD44780U` `[7]` yêu cầu chờ hơn 40 ms sau khi $V_{CC}$ tăng lên 2,7 V, hoặc hơn 15 ms nếu đạt 4,5 V. Hệ thống gửi liên tiếp nibble cao `0x3` ba lần, kèm độ trễ $>4,1\text{ ms}$ và $>100\,\mu\text{s}$. Tiếp theo, hệ thống gửi `0x2` để vào chế độ 4-bit. Các lệnh `0x28`, `0x0C`, `0x06` và `0x01` lần lượt cấu hình 4-bit hai dòng ma trận $5 \times 8$, bật hiển thị tắt con trỏ, tự tăng con trỏ và xóa màn hình. Riêng transistor NPN `SS8050` đóng vai trò khóa đóng cắt phía thấp *low-side switch* cho đèn nền LED. Vì dòng đèn nền điển hình chỉ vài chục mA, tổn hao bão hòa $V_{CE(\text{sat})} \times I_C$ nhỏ hơn nhiều so với giới hạn 300 mW của gói SOT-23 `[11]`.

---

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

---

# CHƯƠNG 4: KẾT QUẢ THIẾT KẾ, KIỂM TRA TRÊN MÁY VÀ KẾ HOẠCH ĐO KIỂM

Chương này trình bày kết quả biên dịch firmware, bộ 11 ca kiểm thử `TC01`–`TC11` và kế hoạch đo kiểm trên bo mạch đã hàn lắp. Số liệu biên dịch và kiểm tra tĩnh mã nguồn đã được xác nhận trực tiếp. Các phép đo trên phần cứng chưa thực hiện, nên kịch bản kiểm thử, phiếu ghi số liệu ở Phụ lục C và ba hình thực nghiệm được trình bày dưới dạng kế hoạch. Cuối chương là phân tích sai số lý thuyết và các hạn chế kỹ thuật của phiên bản hiện tại.

---

## 4.1 Môi trường xây dựng và kết quả biên dịch phần mềm

Firmware được xây dựng bằng PlatformIO với `platform = atmelavr`, `framework = arduino` và lõi `MiniCore` (`board = ATmega8`) theo tệp `firmware/platformio.ini`. Vi điều khiển ATmega8L-8P chạy ở $f_{\text{CPU}} = 8\text{ MHz}$ (`board_build.f_cpu = 8000000L`), khớp với thạch anh `Y1` trên mạch in và giới hạn tần số của biến thể `L` [1]. Chương trình được nạp bằng `avrdude` theo giao thức `stk500v1`, tốc độ `19200 bps` qua cổng `COM15` (`-patmega8 -cstk500v1 -P$UPLOAD_PORT -b19200`).

Về phần cứng, mạch in hai lớp có kích thước 85,00 mm × 85,68 mm, gồm 44 dấu chân linh kiện, 415 đoạn mạch (0,4 / 1,0 / 2,0 mm) và 64 lỗ xuyên. Gói sản xuất Gerber nằm tại `hardware/HuyThuan_Gerber/HuyThuan.zip`.

Lệnh `pio.exe run -d firmware` kết thúc với trạng thái `SUCCESS` (mã thoát `0`). Bảng 4.1 tổng hợp mức dùng bộ nhớ và các chỉ tiêu kiểm tra tĩnh mã nguồn.

*Bảng 4.1: Kết quả biên dịch firmware và kiểm tra tài nguyên trên ATmega8L-8P*

| Chỉ tiêu đánh giá | Kết quả đạt được | Giới hạn trên ATmega8L-8P | Tỷ lệ sử dụng | Đánh giá / Ghi chú |
| :--- | :---: | :---: | :---: | :--- |
| Bộ nhớ Flash ứng dụng | 4068 B | 7680 B *(sau bootloader MiniCore)* | 53,0% | Còn trống 3612 B (47,0%) |
| Bộ nhớ SRAM tĩnh | 156 B | 1024 B | 15,2% | Còn trống 868 B (84,8%) |
| Trạng thái biên dịch | `SUCCESS` (exit code `0`) | — | — | Không có lỗi biên dịch hoặc liên kết |
| Số cảnh báo trình biên dịch | 0 | 0 (mục tiêu) | — | Sạch cảnh báo |
| Kiểm tra token `String` | Không phát hiện | Cấm sử dụng | — | Tránh phân mảnh heap trên 1024 B SRAM |
| Kiểm tra kiểu `float`, `double` | Không phát hiện | Cấm sử dụng | — | Toàn bộ tính toán dùng số nguyên |
| Kiểm tra thư viện `<Wire.h>` | Không phát hiện | Cấm sử dụng | — | Tự triển khai TWI mức thanh ghi kèm giới hạn vòng chờ |

Mức dùng 53,0% Flash và 15,2% SRAM cho thấy hiệu quả của hướng thiết kế trình điều khiển mức thanh ghi. Chuỗi hằng được lưu trong Flash (`PROGMEM`/`PSTR`) và bộ lọc dùng phép dịch bit trên số nguyên. Hình 4.1 minh họa phần đã dùng và phần còn trống của Flash và SRAM.

![Biểu đồ phân bổ tài nguyên bộ nhớ Flash và SRAM trên ATmega8L-8P](figures/fig_04_memory_usage.png)

*Hình 4.1: Biểu đồ phân bổ tài nguyên bộ nhớ Flash và SRAM trên ATmega8L-8P.*

Theo Hình 4.1, còn trống 3612 B Flash và 868 B SRAM. Dư địa SRAM giữ an toàn cho ngăn xếp khi ngắt `INT0` xảy ra giữa lúc `loop()` xử lý TWI hoặc phân tích lệnh UART. Phần còn trống đủ chỗ cho bộ điều khiển vòng kín PID và lưu tham số vào EEPROM nội 512 B [1].

---

## 4.2 Kịch bản kiểm thử các phân hệ

Đề tài xây dựng 11 ca kiểm thử `TC01`–`TC11` để kiểm tra lần lượt từng phân hệ, từ tầng nguồn đến giao tiếp và bảo vệ lỗi. Ca `TC01` thực hiện khi chưa lắp tải động cơ. Các ca sau kiểm tra dạng sóng điều khiển, logic trạng thái, phép đo tốc độ và tình huống sự cố. Bảng 4.2 nêu thao tác, tiêu chí đạt và đại lượng cần ghi cho từng ca.

*Bảng 4.2: Kịch bản kiểm thử chức năng 11 ca TC01–TC11*

| Mã TC | Phân hệ / Hạng mục | Thao tác thực hiện và điều kiện kiểm tra | Tiêu chí đạt (PASS) | Số liệu cần ghi |
| :---: | :--- | :--- | :--- | :--- |
| **TC01** | Khối nguồn và ổn áp `+5 V` | Chưa lắp tải động cơ. Cấp nguồn DC vào domino `J4` đúng cực tính. Đo điện áp sau diode `D5` và đầu ra `U2` (`LM7805`) bằng đồng hồ vạn năng. | Điện áp nhánh logic nằm trong dải 4,8–5,2 V [5], [6]; `U2` không nóng bất thường. | $V_{in}$, $V_{out}$ thực tế, độ gợn nếu có dao động ký |
| **TC02** | Trạng thái khởi động mặc định | Bật nguồn với biến trở `RV1` ở vị trí lớn hơn 0%. Quan sát LCD `DS1` và bản tin đầu tiên trên UART (9600 bps, 8N1). | Hệ thống ở `MODE_POT`, `pot_dir = DIR_STOP` (`DIR=STP`, `PWM=0%`), `log_enabled = 1`; in menu trợ giúp; động cơ không tự quay. | Log khởi động và ảnh LCD |
| **TC03** | PWM thuận/ngược và tăng/giảm tốc mượt | Tại `MODE_BTN`, gửi `V 100`, chờ ổn định, gửi `V -100` rồi gửi `S`. Đo đồng thời `PB1` (`OC1A`) và `PB2` (`OC1B`) bằng dao động ký. | Tần số PWM xấp xỉ 31,25 kHz theo (2.2). Chỉ một kênh phát xung theo chiều quay, kênh kia ở mức thấp. Thời gian tăng 0–100% khoảng 2,5 s theo (3.5). Lệnh `S` đưa cả hai ngõ về thả trôi. | Tần số PWM, thời gian ramp đo được |
| **TC04** | Chuyển chế độ bằng giữ nút `Stop` và lệnh `M` | Cho động cơ quay ở `MODE_POT` tại mức nhiệm vụ cố định. Giữ nút `Stop` (`PD6`) đủ 1500 ms hoặc gửi `M`. Lặp lại để quay về chế độ cũ. | Chế độ đổi qua lại `MODE_POT` ↔ `MODE_BTN`, UART in `MODE BTN` hoặc `MODE POT`. Giá trị `out` được giữ nguyên (bumpless transfer), động cơ không giật về 0%. | Thời gian giữ nút kích hoạt, tốc độ trước và sau khi chuyển |
| **TC05** | Điều khiển tốc độ bằng lệnh UART `V <n>` | Ở `MODE_POT`, lần lượt gửi `V 30`, `V 80`, `V -50`, `V 120` và `V abc`. | Lệnh hợp lệ chuyển hệ thống sang `MODE_BTN`. `V 120` bị kẹp về 100%. `V abc` bị bỏ qua, không đổi trạng thái hay treo chương trình. | Phản hồi UART của từng lệnh |
| **TC06** | Đo tốc độ Encoder và đổi dấu | Cho động cơ quay ổn định chiều thuận, rồi đổi sang chiều ngược ở cùng mức PWM. So `RPM` trên LCD/UART với tốc kế tham chiếu. | `RPM` ổn định theo cửa sổ 200 ms; hai chiều cho hai dấu trái ngược. Nếu dấu bị ngược, đặt `ENCODER_INVERT_DIR = 1` sẽ đảo đúng dấu. | `RPM` hiển thị và `RPM` chuẩn theo hai chiều |
| **TC07** | Hiển thị LCD 16×2 I2C không nhấp nháy | Giữ nguyên chế độ, chiều quay và mức PWM trong 30 s. Quan sát màn hình `WC1602A` (`0x20`) và đo `SCL`/`SDA` nếu có dao động ký. | Hiển thị đúng hai dòng `M:... D:... ...%` và `SPD: ±.... RPM`. Màn hình không nhấp nháy nhờ cơ chế đối chiếu bộ đệm `prev0`/`prev1`. | Nhận xét hiển thị, lưu lượng `SCL` |
| **TC08** | Telemetry UART định kỳ 500 ms | Mở Serial Terminal 9600 bps, 8N1 trong 10 s. Gửi `L` để tắt log, chờ 5 s, rồi gửi `L` để bật lại. | Dòng `MODE=... DIR=... PWM=...% RPM=... FLT=...` xuất đều mỗi 500 ms. Lệnh `L` bật/tắt đúng và không ảnh hưởng vòng điều khiển PWM. | Khoảng thời gian giữa các bản tin |
| **TC09** | Bảo vệ lỗi `~FAULT` và phục hồi | Kéo `~FAULT` (`PD4`) xuống mức thấp, hoặc gây sụt áp `UVLO` trên `DRV8872DDA` [2]. Khi `~FAULT` còn thấp, gửi `F`, `V 50` và `C`. Sau đó nhả `~FAULT` lên cao rồi gửi `C` hoặc nhấn ngắn `Stop`. | `loop()` phát hiện lỗi, đặt `out = 0`, chốt `FLT=1` và LCD hiện `D:FLT`. Lệnh `F`, `V 50` bị từ chối bằng `IGNORED`. Lệnh `C` không xóa lỗi khi chân còn thấp. Chỉ khi `~FAULT` lên cao và nhận `C` hoặc nhấn ngắn `Stop` mới in `FAULT CLEARED`. | Thời gian đáp ứng lỗi, log phục hồi |
| **TC10** | Chống treo khi ngắt kết nối LCD I2C | Khi hệ thống đang chạy, rút module LCD/`PCF8574T` hoặc chập nhẹ đường I2C. Bấm các nút và gửi `S`, `V 40`. | `loop()` không treo nhờ giới hạn `TWI_TIMEOUT_LOOPS = 2000`. Điều khiển động cơ, nút nhấn và UART vẫn phản hồi. | Phản hồi UART và động cơ khi rút LCD |
| **TC11** | Xung đột nút nhấn và nhấn/giữ tăng giảm tốc ở `MODE_BTN` | Ở `MODE_BTN`, nhấn đồng thời `Run_Forward` (`PD7`) và `Run_Backward` (`PD5`). Sau đó nhấn ngắn và nhấn giữ riêng từng nút. | Nhấn đồng thời thì hai lệnh triệt tiêu, mục tiêu tốc độ không đổi. Nhấn từng nút thì `btn_target` đổi theo bước `RAMP_STEP_PCT = 2%` mỗi 50 ms, kẹp trong `-100%..+100%`. | Đáp ứng PWM và log UART khi thao tác nút |

Chưa có ca nào trong Bảng 4.2 được đo trên bo mạch thực, nên mọi kết quả PASS/FAIL còn trống `[cần số liệu: kết quả PASS/FAIL và số liệu đo của 11 ca TC01–TC11]`.

---

## 4.3 Kế hoạch đo kiểm thực nghiệm

Kế hoạch đo kiểm đánh giá đặc tính vòng hở của hệ thống sau khi hàn lắp, bằng hai phiếu ghi số liệu ở Phụ lục C. Bảng C.1 ghi quan hệ giữa chu kỳ nhiệm vụ đặt, điện áp trung bình trên động cơ, tần số PWM và tốc độ Encoder ở cả hai chiều. Giá trị `OCR` trong phiếu tính sẵn theo (3.3). Bảng C.2 ghi dòng nguồn, nhiệt độ `LM7805` và `DRV8872DDA` [2], [5], [6] cùng sai số tốc độ theo tải.

Mỗi điểm đo cần giữ ổn định ít nhất 10 phút trước khi ghi nhiệt độ vỏ linh kiện. Nguồn cấp tại `J4` cần từ khoảng 7,5 V trở lên để `U2` ổn áp đủ 5 V (mục 3.2.7), đồng thời thỏa $V_M \ge 6,5\text{ V}$ của `DRV8872DDA` [2]. Dụng cụ gồm đồng hồ vạn năng, dao động ký, tốc kế tham chiếu độc lập và cảm biến nhiệt tiếp xúc.

Sai số tốc độ tương đối giữa giá trị đọc từ Encoder và giá trị tham chiếu tính theo (4.1):

$$\delta = \frac{|\text{RPM}_{\text{đo}} - \text{RPM}_{\text{chuẩn}}|}{\text{RPM}_{\text{chuẩn}}} \times 100\% \tag{4.1}$$

Trong đó $\text{RPM}_{\text{đo}}$ là tốc độ do vi điều khiển tính từ bộ đếm Encoder theo (2.3), và $\text{RPM}_{\text{chuẩn}}$ là tốc độ từ thiết bị tham chiếu độc lập, cùng đơn vị vòng/phút.

Ba hình dưới đây sẽ hoàn thiện hồ sơ kiểm chứng phần cứng khi có số liệu đo. Hình 4.2 là ảnh mặt trên và mặt dưới bo mạch sau hàn lắp, ghi rõ kích thước tham chiếu và điều kiện chiếu sáng.

`[cần số liệu: ảnh bo mạch PCB sau hàn lắp, mặt trên và mặt dưới]`

*Hình 4.2: Ảnh bo mạch PCB thực tế sau khi hàn lắp và đấu nối nguồn J4, động cơ/Encoder J1, LCD DS1.*

Hình 4.3 là ảnh màn hình dao động ký tại chân `PB1` và `PB2`, tức `OC1A` và `OC1B`, ở các mức nhiệm vụ đại diện 20%, 50% và 80%. Ảnh cần hiện rõ tần số đo so với mục tiêu 31,25 kHz, biên độ và thời gian tăng/giảm sườn xung.

`[cần số liệu: ảnh dao động ký dạng sóng PWM tại OC1A và OC1B]`

*Hình 4.3: Dạng sóng PWM thực tế tại chân OC1A và OC1B đo bằng dao động ký.*

Hình 4.4 là ảnh ghép Serial Terminal (9600 bps, 8N1) và màn hình LCD 16×2 đang hoạt động. Terminal cần hiện menu trợ giúp, lệnh điều khiển và dòng telemetry 500 ms. LCD cần hiện đồng bộ chế độ, chiều quay, phần trăm PWM và `RPM`.

`[cần số liệu: ảnh Serial Terminal và LCD 16×2 khi vận hành thực tế]`

*Hình 4.4: Giao diện Serial Terminal và màn hình LCD 16×2 trong quá trình vận hành thực tế.*

---

## 4.4 Phân tích sai số định lượng và hạn chế

Kiến trúc thuật toán và cấu hình phần cứng cố định cho phép tính các giới hạn sai số lý thuyết ngay cả khi chưa có số liệu đo. Các công thức nền tảng nằm ở Chương 2 và Chương 3, nên mục này chỉ dẫn số hiệu và thay số.

### 4.4.1 Độ phân giải đo tốc độ Encoder

Hàm `motor_rpm_sample()` đếm xung kênh A trên `INT0` trong cửa sổ $T_s$ và quy đổi theo (2.3). Với `ENCODER_PPR = 330` và `ENCODER_SAMPLE_MS = 200`, mỗi xung ứng với $60\,000 / (330 \times 200) \approx 0,91\text{ RPM}$. Sai số lượng tử vì vậy khoảng ±1 xung, tức ±0,91 RPM.

Phép chia số nguyên `int32_t` cắt phần thập phân về phía 0, nên thêm sai số làm tròn dưới 1 RPM (mục 3.4.2). Độ trễ phản ứng tối đa bằng một cửa sổ 200 ms. Biến `enc_ticks` kiểu `int16_t` chứa tối đa 32 767 xung mỗi cửa sổ, ứng với gần 29 788 RPM, nên không tràn với động cơ DC chổi than thông thường.

### 4.4.2 Sai số tốc độ baud của UART

Mục 2.4.2 đã tính theo (2.7): `UBRRL = 51` cho tốc độ thực 9615,38 bps, lệch +0,16% so với 9600 bps. Mức lệch này nhỏ so với dung sai của khung UART 8N1. Sai số tổng còn cộng thêm độ trôi tần số của thạch anh `Y1` theo nhiệt độ `[cần xác minh: dung sai ppm của thạch anh Y1 lắp trên mạch]`.

### 4.4.3 Độ phân giải lượng tử hóa PWM 8-bit

`Timer1` chạy Fast PWM 8-bit, nên `OCR1A`/`OCR1B` nhận giá trị nguyên từ 0 đến 255. Theo (3.3), bước chu kỳ nhiệm vụ nhỏ nhất là $100 / 255 \approx 0,39\%$. Phép chia nguyên cắt phần lẻ, nên mức thực tế có thể thấp hơn mức đặt tối đa dưới 0,39%. Ví dụ `duty = 50%` nạp `OCR = 127`, ứng với $127 / 255 \approx 49,80\%$. Ở dải tốc độ thấp, ma sát tĩnh của động cơ ảnh hưởng nhiều hơn sai lệch này.

### 4.4.4 Các hạn chế kỹ thuật và lưu ý vận hành

Từ thiết kế phần cứng, mã nguồn và phạm vi đồ án, hệ thống có tám hạn chế và lưu ý sau:

- **Điều khiển vòng hở:** `duty_pct` được đặt theo biến trở, nút nhấn hoặc lệnh UART. Encoder chỉ dùng để giám sát tốc độ. Hệ thống chưa có bộ PI/PID để bù sụt tốc khi tải hoặc điện áp nguồn thay đổi.
- **`ENCODER_PPR` cố định trong mã nguồn:** Giá trị mặc định 330 xung/vòng phải sửa tay và biên dịch lại theo động cơ thực. Nếu chọn sai, toàn dải tốc độ đo lệch theo cùng một tỷ lệ.
- **Giải mã Encoder 1×:** Chân `PD3` nối với `INT1` trên phần cứng, nhưng `motor_control.cpp` chỉ bật ngắt cạnh lên `INT0` (`PD2`) và đọc mức `PD3` để xác định chiều. Độ phân giải thấp hơn bốn lần so với giải mã 4× (Bảng 2.3), nên đo tốc độ rất chậm kém mịn.
- **Tổn hao nhiệt trên `LM7805`:** Công suất tiêu tán $P_d$ tính theo (2.8) tăng theo $V_{in}$ [5], [6]. Với nguồn cao như 24–35 V và không có tản nhiệt cho gói `TO-220`, `U2` có thể nóng và kích hoạt bảo vệ quá nhiệt. Nếu nguồn tại `J4` sụt xuống dưới ngưỡng `UVLO` khi động cơ khởi động, `DRV8872DDA` khóa cầu H và kéo `~FAULT` xuống thấp [2].
- **Không đo dòng tải định lượng:** Hệ thống chỉ dựa vào bảo vệ quá dòng `OCP` nội tại và cờ nhị phân `~FAULT` của `DRV8872DDA` [2]. Dòng tức thời chưa được đưa vào ADC để hiển thị hay cảnh báo sớm.
- **Thăm dò `~FAULT` có thể bỏ sót xung ngắn:** Một vòng `loop()` bị chặn tối đa khoảng 66–72 ms khi truyền log UART và vẽ lại LCD trùng nhau, trong khi `OCP` tự thử lại sau khoảng 3 ms (mục 3.4.6). Lỗi kéo dài như `UVLO`, `TSD` hoặc kẹt trục liên tục vẫn được bắt. Xung `OCP` thoáng qua có thể bị bỏ sót nếu rơi đúng vào khung truyền.
- **Thiếu số liệu thực nghiệm và một số xác minh:** Bảng 4.2, Bảng C.1 và Bảng C.2 chưa có kết quả đo. Trước khi sản xuất lặp lại, cần xác minh báo cáo ERC/DRC và độ dày đồng gia công theo mục 3.3. Các ngưỡng `V_UVLO`, `I_OCP` và `T_SD` trong datasheet `SLVSCZ0C` cũng cần đối chiếu lại theo mục 2.1.2. Hãng sản xuất thực tế của `SS34` và `SS8050` cũng chưa rõ, xem mục 2.5 [2], [9], [10], [11].
- **Lưu ý lắp ráp phần cứng:** Cầu hàn `JP1` mở mặc định, nên phải hàn chập để bật đèn nền LCD. Cầu hàn `JP2` mở mặc định để cách ly nguồn ISP khỏi `J4`. Rào cắm `J5` dùng thứ tự chân tùy chỉnh, khác chuẩn AVR ISP 6 chân (Phụ lục A).

---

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
