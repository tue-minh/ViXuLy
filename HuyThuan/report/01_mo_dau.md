# TÓM TẮT

Báo cáo trình bày thiết kế phần cứng và phần mềm cho hệ thống điều khiển, giám sát tốc độ động cơ điện một chiều (DC) chổi than dùng vi điều khiển ATmega8L-8P và IC cầu H DRV8872DDA. Đề tài hướng tới một mạch in (PCB) hai lớp nhỏ gọn kèm firmware tối ưu tài nguyên, thực hiện điều chế độ rộng xung (PWM), đảo chiều, tăng/giảm tốc mượt, đo tốc độ vòng quay, giám sát đa kênh và chốt lỗi phần cứng.

Về phần cứng, mạch in được thiết kế trên KiCad với kích thước 85,00 mm × 85,68 mm (44 dấu chân linh kiện, 415 đường mạch, 64 lỗ xuyên) và đã xuất gói sản xuất Gerber (`HuyThuan.zip`). Bo mạch tích hợp nguồn ổn áp tuyến tính LM7805, tầng công suất DRV8872DDA, bộ mở rộng I2C PCF8574T điều khiển màn hình LCD 16×2 WC1602A, biến trở điều tốc, ba nút nhấn, đầu nối bộ mã hóa vòng quay (Encoder) và cổng UART.

Về phần mềm, firmware được tổ chức thành các mô-đun C/C++ trên PlatformIO/MiniCore (8 MHz), điều khiển ngoại vi trực tiếp ở mức thanh ghi trong vòng lặp không chặn. Hệ thống phát PWM 31,25 kHz, lọc trung bình trượt hàm mũ (EMA) bằng số nguyên, đếm xung Encoder qua ngắt ngoài `INT0`, hỗ trợ giao diện dòng lệnh UART 9600 bps và ngắt công suất tức thì khi `~FAULT` xuống thấp. Bản biên dịch thành công với 0 cảnh báo, chiếm 4068 / 7680 B Flash (53,0%) và 156 / 1024 B SRAM (15,2%), không dùng `String`, `float`, `double` hay `<Wire.h>`. Tại thời điểm lập báo cáo, đề tài chưa có dữ liệu đo thực nghiệm; các kịch bản kiểm thử và khung đánh giá sai số đã sẵn sàng cho giai đoạn đo kiểm.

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
| **EMA** | Exponential Moving Average | Trung bình trượt hàm mũ |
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

| Số hiệu | Tên hình | Loại / Trạng thái |
| :--- | :--- | :--- |
| **Hình 2.1** | Sơ đồ khối ngoại vi liên quan trên vi điều khiển ATmega8L-8P và IC cầu H DRV8872DDA | Khung placeholder (chờ chèn ảnh) |
| **Hình 2.2** | Dạng sóng PWM điều khiển động cơ DC và xung vuông hai pha A/B từ Encoder quang | Khung placeholder (chờ chèn ảnh) |
| **Hình 3.1** | Sơ đồ khối tổng thể hệ thống | Hình sinh tự động (`figures/fig_01_system_block.png`) |
| **Hình 3.2** | Sơ đồ nguyên lý mạch tổng thể thiết kế trên KiCad | Khung placeholder (chờ xuất ảnh từ `hardware/hardware.kicad_sch`) |
| **Hình 3.3** | Bản vẽ bố trí mạch in PCB 2 lớp (`F.Cu`, `B.Cu`) | Khung placeholder (chờ xuất ảnh từ `hardware/hardware.kicad_pcb`) |
| **Hình 3.4** | Mô hình 3D bo mạch PCB hoàn thiện | Khung placeholder (chờ xuất ảnh từ KiCad 3D Viewer) |
| **Hình 3.5** | Lưu đồ thuật toán vòng lặp không chặn trong firmware | Hình sinh tự động (`figures/fig_02_firmware_flow.png`) |
| **Hình 3.6** | Sơ đồ máy trạng thái các chế độ hoạt động và xử lý lỗi | Hình sinh tự động (`figures/fig_03_mode_state_machine.png`) |
| **Hình 4.1** | Biểu đồ phân bổ tài nguyên bộ nhớ Flash và SRAM trên ATmega8L-8P (dữ liệu từ kết quả biên dịch PlatformIO/MiniCore) | Hình sinh tự động (`figures/fig_04_memory_usage.png`) |
| **Hình 4.2** | Bo mạch PCB thực tế sau khi hàn lắp linh kiện và đấu nối thử nghiệm | Khung placeholder (chờ chụp ảnh thực tế) |
| **Hình 4.3** | Dạng sóng PWM thực tế tại chân `OC1A` và `OC1B` đo bằng dao động ký | Khung placeholder (chờ chụp ảnh dao động ký) |
| **Hình 4.4** | Giao diện Serial Terminal và hiển thị LCD 16×2 trong quá trình vận hành thực tế | Khung placeholder (chờ chụp ảnh thực tế) |

---

# DANH MỤC BẢNG BIỂU

| Số hiệu | Tên bảng | Vị trí |
| :--- | :--- | :--- |
| **Bảng 2.1** | Bảng chân trị điều khiển mạch cầu H DRV8872DDA | Chương 2, Mục 2.1.2 |
| **Bảng 2.2** | Cơ chế bảo vệ phần cứng tích hợp trên IC cầu H DRV8872DDA | Chương 2, Mục 2.1.2 |
| **Bảng 2.3** | So sánh giải mã Encoder 1× cạnh lên kênh A và giải mã vuông pha 4× | Chương 2, Mục 2.2.2 |
| **Bảng 2.4** | Tổng hợp thông số kỹ thuật và lưu ý thiết kế các linh kiện chính | Chương 2, Mục 2.5 |
| **Bảng 3.1** | Phân bổ toàn bộ 28 chân vi điều khiển `U1` (`ATmega8L-8P`, PDIP-28) | Chương 3, Mục 3.1 |
| **Bảng 3.2** | Tóm tắt các khối mạch nguyên lý và linh kiện chính (BOM chi tiết 44 linh kiện tham chiếu Phụ lục A, Bảng A.1) | Chương 3, Mục 3.2.6 |
| **Bảng 3.3** | Tập lệnh giao diện dòng lệnh UART CLI (`9600 bps`, `8N1`, không phân biệt hoa/thường) | Chương 3, Mục 3.4.5 |
| **Bảng 3.4** | Bảng định thời các tác vụ `millis()` và ánh xạ cấu hình firmware (`firmware/include/config.h`) | Chương 3, Mục 3.4.6 |
| **Bảng 4.1** | Kết quả biên dịch firmware và kiểm tra tài nguyên trên ATmega8L-8P | Chương 4, Mục 4.1 |
| **Bảng 4.2** | Kịch bản kiểm thử chức năng các phân hệ phần cứng và phần mềm | Chương 4, Mục 4.2 |
| **Bảng 4.3** | Khung kết quả đo đặc tính PWM và tốc độ động cơ theo chu kỳ nhiệm vụ đặt | Chương 4, Mục 4.3 |
| **Bảng 4.4** | Khung kiểm thử dòng tải, nhiệt độ IC và sai số đo tốc độ | Chương 4, Mục 4.3 |
| **Bảng A.1** | Danh mục linh kiện (BOM) đầy đủ trên bo mạch PCB (44 linh kiện) | Phụ lục A |
| **Bảng B.1** | Ánh xạ các thanh ghi ATmega8L-8P sử dụng trực tiếp trong firmware | Phụ lục B |

---

# CHƯƠNG 1: MỞ ĐẦU

## 1.1 Đặt vấn đề và tính cấp thiết

Động cơ điện một chiều (DC) chổi than được dùng rộng rãi trong cơ cấu truyền động nhỏ, mô hình thí nghiệm và thiết bị tự động hóa cơ bản nhờ cấu tạo đơn giản, dễ đảo chiều và điều chỉnh tốc độ bằng điện áp phần ứng [cần nguồn: tài liệu ứng dụng hoặc giáo trình truyền động điện cơ bản]. Trong thực tế vận hành, bài toán điều khiển động cơ DC không dừng ở việc thay đổi tốc độ mà còn đòi hỏi khởi động và giảm tốc êm để hạn chế dòng khởi động, giám sát tốc độ trục thực tế, tương tác linh hoạt tại chỗ lẫn từ máy tính, và ngắt công suất kịp thời khi xảy ra sự cố nguồn, quá dòng hoặc quá nhiệt.

Các mạch cầu H lắp rời bằng transistor lưỡng cực (BJT) hoặc MOSFET rời thường chiếm nhiều diện tích, đòi hỏi mạch kích phức tạp và dễ hư hỏng nếu xuất hiện trùng dẫn hoặc kẹt trục động cơ. Ngược lại, IC cầu H tích hợp DRV8872DDA (Texas Instruments) gộp bốn MOSFET công suất, dải điện áp cấp động cơ $V_M$ từ 6,5 V đến 45 V, dòng đỉnh 3,6 A, hỗ trợ điều chế độ rộng xung (Pulse-Width Modulation — PWM) tới 100 kHz và tích hợp sẵn các cơ chế khóa sụt áp (UVLO), bảo vệ quá dòng (OCP), tự ngắt quá nhiệt (TSD) kèm chân báo lỗi `~FAULT` [2]. Khi phối hợp cùng vi điều khiển (Microcontroller Unit — MCU) ATmega8L-8P (họ AVR 8-bit, kiểu đóng gói cắm lỗ DIP-28) tích hợp sẵn `Timer1` xuất PWM, bộ chuyển đổi tương tự – số (ADC) 10-bit, ngắt ngoài `INT0`, giao tiếp hai dây (TWI/I2C) và bộ thu phát bất đồng bộ (USART) [1], toàn bộ chức năng điều khiển và giám sát có thể hội tụ trên một mạch in (PCB) hai lớp gọn nhẹ.

Thách thức kỹ thuật chính của phương án này nằm ở giới hạn bộ nhớ nghiêm ngặt của ATmega8L-8P: chỉ có 8 KB Flash (còn 7680 B cho ứng dụng sau bootloader MiniCore) và 1024 B SRAM [1]. Nếu xây dựng phần mềm dựa trên các thư viện cấp cao như `<Wire.h>`, chuỗi động `String` hoặc phép toán dấu phẩy động, mã nguồn dễ tràn bộ nhớ hoặc gây treo vòng lặp khi bus giao tiếp gặp lỗi. Vì vậy, đề tài *“Thiết kế hệ thống điều khiển và giám sát tốc độ động cơ DC sử dụng vi điều khiển ATmega8L-8P và IC cầu H DRV8872DDA”* được thực hiện nhằm xây dựng đồng bộ một thiết kế PCB hai lớp sẵn sàng gia công cùng bộ firmware viết theo hướng trình điều khiển mức thanh ghi, vận hành không chặn và dễ kiểm chứng theo từng phân hệ.

## 1.2 Mục tiêu đề tài

**Mục tiêu tổng quát:** Thiết kế hoàn chỉnh phần cứng mạch in hai lớp và xây dựng firmware tối ưu cho hệ thống điều khiển, giám sát tốc độ động cơ DC chổi than sử dụng ATmega8L-8P và DRV8872DDA, đáp ứng yêu cầu an toàn vận hành và sẵn sàng cho giai đoạn đo kiểm thực nghiệm.

Từ mục tiêu tổng quát, đề tài xác lập năm mục tiêu cụ thể:

- **`MT1` — Thiết kế mạch nguyên lý và mạch in PCB 2 lớp trên KiCad:** Hoàn thiện sơ đồ nguyên lý và bố trí bo mạch hai lớp tách biệt vùng công suất và vùng tín hiệu cho hệ thống ATmega8L-8P, DRV8872DDA, khối nguồn ổn áp, Encoder và LCD I2C; xuất được bộ tệp sản xuất Gerber.
- **`MT2` — Điều khiển động cơ DC bằng PWM 31,25 kHz, đảo chiều, tăng/giảm tốc mượt và hai chế độ hoạt động:** Cấu hình `Timer1` xuất xung PWM tần số 31,25 kHz trên ngưỡng nghe được, hỗ trợ chế độ thả trôi khi dừng, đảo chiều an toàn, tăng/giảm tốc theo đường dốc (ramp) và chuyển đổi bảo toàn tốc độ giữa chế độ biến trở (`MODE_POT`) và chế độ nút nhấn/UART (`MODE_BTN`).
- **`MT3` — Đo tốc độ Encoder qua ngắt ngoài và lọc số EMA cho biến trở:** Thực hiện đếm xung bộ mã hóa vòng quay (Encoder) bằng ngắt ngoài `INT0` kết hợp xác định chiều quay từ kênh B, đọc nguyên tử trong cửa sổ thời gian cố định và áp dụng bộ lọc trung bình trượt hàm mũ (EMA) bằng số nguyên cho tín hiệu ADC từ biến trở điều tốc.
- **`MT4` — Giám sát đa kênh LCD 16×2 I2C, UART CLI và bảo vệ lỗi phần cứng `~FAULT`:** Triển khai trình điều khiển giao tiếp I2C (qua chip mở rộng PCF8574T [3], [4] tới màn hình LCD 16×2 WC1602A [7], [8]) có cơ chế thoát chờ chống treo bus, xây dựng giao diện dòng lệnh UART (CLI) kèm xuất log định kỳ, và thiết lập logic chốt lỗi khóa công suất tức thì khi chân `~FAULT` tích cực thấp.
- **`MT5` — Tối ưu firmware, không cảnh báo và xây dựng kịch bản kiểm thử:** Đảm bảo mã nguồn không sử dụng `String`, `float`, `double` hay `<Wire.h>`, biên dịch sạch không cảnh báo trong giới hạn Flash và SRAM của ATmega8L-8P, đồng thời thiết lập đầy đủ kịch bản kiểm thử và khung đánh giá sai số cho phần cứng thực tế.

## 1.3 Đối tượng và phạm vi nghiên cứu

**Đối tượng nghiên cứu:** Hệ thống điều khiển và giám sát tốc độ động cơ DC chổi than có gắn Encoder quang tăng dần hai kênh A/B, xây dựng trên nền tảng vi điều khiển ATmega8L-8P ($f_{\text{CPU}} = 8\text{ MHz}$), IC cầu H DRV8872DDA, màn hình LCD 16×2 giao tiếp I2C (PCF8574T) và giao tiếp nối tiếp UART.

**Phạm vi thực hiện của đề tài:**

- Thiết kế sơ đồ nguyên lý, tính toán kiểm chứng các linh kiện thụ động chủ chốt, bố trí PCB hai lớp (`85,00 mm × 85,68 mm`) và xuất gói dữ liệu sản xuất Gerber trên phần mềm KiCad.
- Xây dựng firmware hoàn chỉnh theo kiến trúc mô-đun C/C++ trên PlatformIO/MiniCore, bao gồm điều khiển PWM, ramp, hai chế độ vận hành, đo xung Encoder (giải mã 1× cạnh lên kênh A kết hợp đọc mức kênh B), lọc EMA biến trở, hiển thị LCD I2C, điều khiển/giám sát UART CLI và bảo vệ lỗi `~FAULT`.
- Kiểm chứng tĩnh mã nguồn, biên dịch kiểm tra tài nguyên bộ nhớ Flash/SRAM, phân tích các sai số lý thuyết và xây dựng bộ 10 ca kiểm thử (`TC01`–`TC10`) cùng khung bảng đo thực nghiệm.

**Giới hạn và các nội dung chưa thực hiện:**

- **Cấu trúc điều khiển vòng hở có giám sát tốc độ:** Ở phiên bản hiện tại, tín hiệu Encoder chỉ dùng để đo và hiển thị tốc độ quay (RPM) trên LCD/UART, **chưa** triển khai bộ điều khiển vòng kín PI/PID để tự động bù tải khi mô-men hoặc điện áp nguồn thay đổi.
- **Giải mã Encoder 1×:** Firmware chỉ kích hoạt ngắt ngoài `INT0` (`PD2`) và đọc mức logic chân `PD3`, **chưa** kích hoạt ngắt `INT1` cho giải mã 4× quadrature; tham số `ENCODER_PPR` (mặc định 330 xung/vòng) còn cố định trong tệp cấu hình.
- **Chưa có dữ liệu đo thực nghiệm:** Tại thời điểm lập báo cáo, bo mạch chưa được hàn lắp để đo đạc thực tế bằng đồng hồ vạn năng, dao động ký hay đồng hồ đo tốc độ tham chiếu; chưa có báo cáo ERC/DRC chính thức từ KiCad và ảnh chụp phần cứng vận hành. Mọi số liệu đo còn thiếu được đánh dấu tường minh bằng thẻ `[cần số liệu: ...]` hoặc `[cần xác minh]` trong các chương liên quan.

## 1.4 Phương pháp thực hiện

Để bảo đảm tính nhất quán giữa thiết kế phần cứng, phần mềm và quy trình đánh giá, đề tài áp dụng chuỗi bốn bước kỹ thuật sau:

1. **Khảo sát tài liệu kỹ thuật và lựa chọn linh kiện:** Thu thập, đối chiếu các thông số giới hạn từ datasheet chính thức của vi điều khiển ATmega8L-8P [1], IC cầu H DRV8872DDA [2], bộ mở rộng I/O PCF8574T [3], [4], các linh kiện nguồn/bảo vệ và bộ điều khiển màn hình LCD [7], [8].
2. **Thiết kế mạch nguyên lý và PCB trên KiCad:** Xây dựng sơ đồ nguyên lý theo từng khối chức năng, kiểm chứng giá trị linh kiện (điện trở kéo lên I2C, hạn dòng đèn nền, điều kiện áp/nhiệt ổn áp tuyến tính), bố trí linh kiện và đi dây trên mạch in hai lớp, sau đó xuất gói tệp Gerber sẵn sàng gia công.
3. **Lập trình firmware mô-đun trên PlatformIO/MiniCore:** Tổ chức mã nguồn C/C++ tách biệt theo chức năng (`config.h`, `motor_control`, `buttons`, `lcd_i2c`, `uart_cli`, `main.cpp`), sử dụng thanh ghi phần cứng trực tiếp, kiểu số nguyên cố định độ rộng và lập lịch vòng lặp không chặn bằng `millis()`.
4. **Biên dịch kiểm tra tĩnh, thiết lập kịch bản kiểm thử và phân tích sai số lý thuyết:** Biên dịch firmware bằng `pio.exe run -d firmware` để xác nhận trạng thái thành công, mức sử dụng Flash/SRAM và 0 cảnh báo; quét tĩnh nhằm loại trừ token cấm (`String`, `float`, `double`, `<Wire.h>`); đồng thời tính toán các giới hạn sai số lý thuyết (độ phân giải đo RPM, sai số baud UART, lượng tử hóa PWM 8-bit) và xây dựng quy trình kiểm thử `TC01`–`TC10` chuẩn bị cho nghiệm thu phần cứng.

## 1.5 Bố cục báo cáo

Ngoài phần mở đầu gồm Tóm tắt, các danh mục tra cứu và Chương 1, báo cáo được cấu trúc thành bốn chương tiếp theo, danh mục Tài liệu tham khảo và hai phụ lục:

- **Chương 1 — Mở đầu:** Trình bày bài toán thực tiễn, mục tiêu `MT1`–`MT5`, đối tượng và phạm vi giới hạn, phương pháp thực hiện cùng bố cục báo cáo.
- **Chương 2 — Tổng quan và cơ sở lý thuyết:** Trình bày nguyên lý điều khiển động cơ DC bằng PWM và cầu H DRV8872DDA, cơ sở đo tốc độ Encoder và lọc số EMA, kiến trúc ngoại vi ATmega8L-8P, giao thức TWI/I2C và UART, cùng bảng tổng hợp thông số bảy nhóm linh kiện chính.
- **Chương 3 — Thiết kế hệ thống phần cứng và phần mềm:** Mô tả kiến trúc tổng thể, phân bổ 28 chân ATmega8L-8P, thiết kế mạch nguyên lý và tính toán kiểm chứng linh kiện, thông số PCB hai lớp trên KiCad, cũng như kiến trúc mô-đun, lưu đồ vòng lặp không chặn, máy trạng thái và chi tiết cài đặt các mô-đun firmware.
- **Chương 4 — Triển khai, kiểm thử và đánh giá kết quả:** Báo cáo kết quả đã kiểm chứng về biên dịch và tài nguyên bộ nhớ, trình bày bộ 10 kịch bản kiểm thử (`TC01`–`TC10`), khung bảng đo thực nghiệm chờ bổ sung số liệu, phân tích sai số định lượng lý thuyết và tổng hợp các hạn chế kỹ thuật cần lưu ý khi vận hành.
- **Chương 5 — Kết luận và hướng phát triển:** Đối chiếu kết quả thực tế với từng mục tiêu `MT1`–`MT5` (tách rõ phần đã hoàn thành và phần chờ đo kiểm), sau đó đề xuất các hướng nâng cấp tiếp theo như điều khiển vòng kín PID, giải mã Encoder 4× và cải tiến tầng nguồn.
- **Tài liệu tham khảo:** Liệt kê 12 nguồn tài liệu kỹ thuật, datasheet và đặc tả giao thức chuẩn IEEE đã trích dẫn trong báo cáo.
- **Phụ lục A và Phụ lục B:** Cung cấp danh mục linh kiện (BOM) đầy đủ 44 linh kiện trên PCB (`Bảng A.1`), ánh xạ toàn bộ thanh ghi ATmega8L-8P sử dụng trực tiếp trong firmware (`Bảng B.1`) và cây thư mục dự án.
