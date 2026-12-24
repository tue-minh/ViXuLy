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

---

# CHƯƠNG 2: TỔNG QUAN VÀ CƠ SỞ LÝ THUYẾT

Chương này trình bày cơ sở lý thuyết và tổng quan các linh kiện cốt lõi của hệ thống điều khiển, giám sát tốc độ động cơ điện một chiều (DC) chổi than sử dụng vi điều khiển (MCU) ATmega8L-8P và IC cầu H DRV8872DDA. Nội dung bao gồm nguyên lý điều chế độ rộng xung (Pulse-Width Modulation — PWM) kết hợp mạch cầu H, cơ sở đo tốc độ bằng bộ mã hóa vòng quay (Encoder) quang hai kênh và lọc số trung bình trượt hàm mũ (Exponential Moving Average — EMA), kiến trúc ngoại vi của ATmega8L-8P, hai giao thức truyền thông nối tiếp TWI/I2C và UART, cùng bảng tổng hợp thông số kỹ thuật đã kiểm chứng của các linh kiện chính trên mạch.

## 2.1 Nguyên lý điều khiển động cơ DC bằng PWM và mạch cầu H

### 2.1.1 Nguyên lý điều chỉnh điện áp trung bình bằng PWM

Tốc độ không tải và mô-men của động cơ DC chổi than phụ thuộc trực tiếp vào điện áp đặt lên hai đầu phần ứng. Thay vì hạ áp bằng phần tử tuyến tính làm tiêu tán công suất lớn dưới dạng nhiệt, phương pháp PWM đóng cắt nguồn cấp một chiều $U_{\text{nguồn}}$ theo chu kỳ cố định $T_{\text{PWM}}$ và thay đổi tỷ lệ thời gian dẫn $t_{\text{on}}$ trong mỗi chu kỳ. Do độ tự cảm phần ứng $L_a$ và quán tính cơ học của rô-to đóng vai trò như một bộ lọc thông thấp tự nhiên, dòng điện và tốc độ động cơ đáp ứng theo giá trị điện áp trung bình thay vì dao động tức thời theo từng xung vuông `[cần nguồn: giáo trình truyền động điện hoặc tài liệu ứng dụng điều khiển tốc độ động cơ DC bằng PWM]`.

Gọi $D = t_{\text{on}} / T_{\text{PWM}}$ là chu kỳ nhiệm vụ (*duty cycle*, $0 \le D \le 1$). Trong mô hình lý tưởng (bỏ qua điện áp rơi trên khóa bán dẫn và giả thiết dòng phần ứng liên tục), điện áp phần ứng trung bình $U_{\text{tb}}$ đặt lên động cơ được xác định bởi công thức (2.1):

$$U_{\text{tb}} = D \cdot U_{\text{nguồn}} \tag{2.1}$$

trong đó $U_{\text{tb}}$ là điện áp trung bình cấp cho phần ứng động cơ (V), $D$ là chu kỳ nhiệm vụ không thứ nguyên ($0 \le D \le 1$), và $U_{\text{nguồn}}$ là điện áp nguồn cấp cho tầng công suất cầu H (V; tương ứng ký hiệu $V_M$ trong tài liệu kỹ thuật DRV8872 `[2]`). Trong thực tế vận hành, điện áp hiệu dụng trên cuộn dây phần ứng nhỏ hơn giá trị lý thuyết một lượng tương ứng sụt áp dẫn thuận $I_a \cdot R_{\text{DS(on)}}$ của các khóa MOSFET trong mạch cầu H.

Lựa chọn tần số sóng mang PWM $f_{\text{PWM}} = 1 / T_{\text{PWM}}$ cần cân bằng hai yêu cầu trái ngược. Nếu tần số quá thấp, độ gợn dòng điện phần ứng tăng gây rung mô-men, đồng thời dải tần từ khoảng 20 Hz đến 20 kHz nằm trong ngưỡng nghe được của tai người nên cuộn dây và lá thép động cơ có thể phát ra tiếng rít khó chịu. Ngược lại, nếu tần số quá cao, tổn hao chuyển mạch trên khóa bán dẫn và nhiễu điện từ (EMI) tăng theo tần số `[cần nguồn: tài liệu hướng dẫn lựa chọn tần số PWM cho động cơ DC chổi than]`.

Với vi điều khiển ATmega8L-8P chạy ở tần số xung nhịp hệ thống $f_{\text{CPU}} = 8\text{ MHz}$, bộ hẹn giờ/bộ đếm (Timer/Counter) 16-bit `Timer1` cấu hình ở chế độ Fast PWM 8-bit cho phép tạo sóng mang với tần số xác định theo công thức (2.2) `[1]`:

$$f_{\text{PWM}} = \frac{f_{\text{CPU}}}{N \cdot 256} \tag{2.2}$$

trong đó $f_{\text{CPU}}$ là tần số xung nhịp CPU (Hz), $N$ là hệ số chia tần (*prescaler*) của `Timer1` (không thứ nguyên), và hằng số $256$ ứng với độ phân giải 8-bit ($2^8$ mức đếm từ `0` đến `255`). Khi đặt $f_{\text{CPU}} = 8\,000\,000\text{ Hz}$ và chọn $N = 1$ (`clk/1`), tần số ngõ ra PWM đạt $f_{\text{PWM}} = 8\,000\,000 / 256 = 31\,250\text{ Hz} = 31,25\text{ kHz}$. Mức tần số này vừa nằm trên ngưỡng nghe được (~20 kHz) để loại bỏ tiếng rít động cơ, vừa nằm sâu dưới giới hạn làm việc tối đa 100 kHz của IC cầu H DRV8872DDA `[2]`.

### 2.1.2 Mạch cầu H và bảng chân trị điều khiển IC DRV8872DDA

Động cơ DC chổi than muốn đảo chiều quay phải đảo cực tính điện áp giữa hai đầu phần ứng. Mạch cầu H gồm bốn khóa bán dẫn bố trí thành hai nhánh nửa cầu đối xứng giải quyết yêu cầu này mà không cần nguồn đôi. So với mạch cầu H lắp rời bằng transistor lưỡng cực (BJT) hoặc MOSFET — đòi hỏi mạch kích cực cổng phía cao (*high-side gate driver*), bảo vệ chống trùng dẫn (*shoot-through*) và mạch cảm biến dòng ngoài — IC cầu H tích hợp DRV8872DDA (Texas Instruments) gộp bốn MOSFET công suất, mạch điều khiển logic và khối bảo vệ nội tại trong cùng một gói linh kiện dán bề mặt (SMD) HTSOP-8 có đệm tản nhiệt PowerPAD `[2]`.

DRV8872DDA hoạt động trong dải điện áp cấp động cơ $V_M$ từ 6,5 V đến 45 V, cho dòng đỉnh tối đa 3,6 A (dòng hiệu dụng liên tục khoảng 2 A RMS theo tài liệu phân phối `[cần xác minh: giá trị dòng liên tục/RMS chính thức trong bảng Recommended Operating Conditions của datasheet SLVSCZ0C]`) `[2]`. Hai ngõ vào điều khiển `IN1` và `IN2` đều tích hợp điện trở kéo xuống nội, bảo đảm cầu H ở trạng thái an toàn khi chân vi điều khiển chưa khởi tạo hoặc ở trạng thái trở kháng cao. Bảng 2.1 tổng hợp bảng chân trị điều khiển của IC DRV8872DDA trích từ datasheet `SLVSCZ0C` `[2]`.

*Bảng 2.1: Bảng chân trị điều khiển mạch cầu H DRV8872DDA [2]*

| `IN1` | `IN2` | `OUT1` | `OUT2` | Chế độ hoạt động / Trạng thái cầu H |
| :---: | :---: | :---: | :---: | :--- |
| 0 | 0 | High-Z | High-Z | Thả trôi (*Coast*); vào chế độ ngủ công suất thấp (*Sleep*) sau 1 ms |
| 0 | 1 | L | H | Quay ngược (*Reverse*); dòng đi từ `OUT2` sang `OUT1` |
| 1 | 0 | H | L | Quay thuận (*Forward*); dòng đi từ `OUT1` sang `OUT2` |
| 1 | 1 | L | L | Phanh động năng (*Brake* / *slow decay*); dòng tuần hoàn qua MOSFET nhánh thấp |

Khi điều khiển tốc độ bằng tín hiệu PWM, có hai cách phối hợp trạng thái tắt xung giữa các chu kỳ dẫn (*decay mode*):

- **PWM kết hợp thả trôi (*Fast decay / Coast*):** Khi quay thuận, `IN1` nhận tín hiệu PWM còn `IN2` giữ ở mức thấp (`0`). Trong khoảng $t_{\text{on}}$ (`IN1=1, IN2=0`), dòng điện đi từ nguồn $V_M$ qua động cơ; trong khoảng $t_{\text{off}}$ (`IN1=0, IN2=0`), cả hai nhánh `OUT1`/`OUT2` chuyển sang trở kháng cao (High-Z), dòng tự cảm cuộn dây suy giảm nhanh qua các đi-ốt ký sinh (*body diodes*) trả năng lượng về nguồn `[2]`. Cách điều khiển này giảm tổn hao dẫn lặp lại và giúp động cơ quay trôi tự nhiên khi chu kỳ nhiệm vụ bằng 0%.
- **PWM kết hợp phanh động năng (*Slow decay / Brake*):** Khi quay thuận, một ngõ giữ ở mức cao (`1`) và ngõ còn lại đảo PWM (`1`/`0`), luân phiên giữa trạng thái dẫn (`1`/`0` hoặc `0`/`1`) và trạng thái phanh (`1`/`1`). Trong khoảng `1`/`1`, hai MOSFET nhánh thấp nối tắt hai đầu phần ứng, khiến dòng điện tự cảm tuần hoàn chậm qua mạch vòng trở kháng thấp. Phương pháp này giảm độ gợn dòng và giữ tuyến tính tốc độ ở tải nhẹ tốt hơn, nhưng làm tăng nhiệt trên khóa nhánh thấp và ghì hãm rô-to khi giảm nhanh chu kỳ nhiệm vụ.

Đối với đề tài này, việc cấp PWM trực tiếp vào `IN1` (`OC1A`) hoặc `IN2` (`OC1B`) trong khi giữ ngõ còn lại ở mức `0` (cấu hình *Coast* khi tắt xung) phù hợp với kiến trúc điều khiển vòng hở có tăng/giảm tốc mượt (*ramp*). Khi đặt chu kỳ nhiệm vụ về 0%, cả hai ngõ đều bằng `0`, trục động cơ thả trôi an toàn và tránh phát sinh xung hãm đột ngột; nếu giữ `IN1 = IN2 = 0` lâu hơn 1 ms, DRV8872DDA còn tự động chuyển sang chế độ ngủ công suất thấp giúp giảm dòng tĩnh `[2]`.

Ngoài chức năng điều khiển cầu H, DRV8872DDA cung cấp chân báo lỗi hở máng (*open-drain*) `nFAULT` (ký hiệu `~FAULT` trong báo cáo), tích cực ở mức thấp (*active-LOW*). Do cấu trúc hở máng không có nguồn kéo lên bên trong, mạch ngoài bắt buộc phải bố trí điện trở kéo lên (*pull-up resistor*) lên nguồn logic 5 V để vi điều khiển đọc ổn định mức cao khi bình thường và mức thấp khi xảy ra sự cố `[2]`. Ba cơ chế bảo vệ phần cứng chính được tổng hợp trong Bảng 2.2.

*Bảng 2.2: Cơ chế bảo vệ phần cứng tích hợp trên IC cầu H DRV8872DDA [2]*

| Cơ chế bảo vệ | Điều kiện kích hoạt | Phản ứng của cầu H và chân `nFAULT` | Cơ chế phục hồi |
| :--- | :--- | :--- | :--- |
| Khóa sụt áp (**UVLO**) | $V_M < V_{\text{UVLO}}$ | Tắt toàn bộ cầu H; kéo `nFAULT` xuống mức thấp (`LOW`) | Tự phục hồi khi $V_M$ vượt ngưỡng $V_{\text{UVLO}}$ `[cần xác minh: ngưỡng min/typ/max trong SLVSCZ0C]` |
| Bảo vệ quá dòng (**OCP**) | $I_{\text{OUT}} > I_{\text{OCP}}$ kéo dài hơn $t_{\text{OCP}}$ ($I_{\text{OCP}} \approx 4,5\text{ A}$ typ.) | Ngắt cầu H bảo vệ MOSFET; kéo `nFAULT` xuống `LOW` | Tự thử khởi động lại sau $t_{\text{RETRY}} \approx 3\text{ ms}$ `[cần xác minh: dung sai min/typ/max trong SLVSCZ0C]` |
| Bảo vệ quá nhiệt (**TSD**) | Nhiệt độ mối nối $T_J > T_{\text{SD}}$ ($T_{\text{SD}} \approx 150\,^\circ\text{C}$ typ.) | Tắt cầu H; kéo `nFAULT` xuống `LOW` | Tự phục hồi khi $T_J < T_{\text{SD}} - T_{\text{HYS}}$ [cần xác minh: giá trị T_SD, T_HYS trong SLVSCZ0C] |

Việc kết hợp chân `nFAULT` với logic chốt lỗi (*fault latch*) trong phần mềm cho phép hệ thống không chỉ dựa vào cơ chế tự thử lại của IC mà còn khóa ngõ ra PWM ngay lập tức cho đến khi người vận hành xác nhận lỗi đã được khắc phục. Mối liên kết giữa các ngoại vi điều khiển trên vi điều khiển ATmega8L-8P và IC cầu H DRV8872DDA được minh họa tổng quan tại Hình 2.1.

> **[VỊ TRÍ CHÈN HÌNH 2.1]**
> - **Nội dung cần thể hiện:** Khối CPU lõi AVR 8-bit, bộ nhớ Flash/SRAM/EEPROM, `Timer1` (`OC1A`/`PB1`, `OC1B`/`PB2`), ngắt ngoài `INT0`/`PD2` và chân đọc chiều `PD3`, `ADC0`/`PC0`, khối `TWI` (`PC4`/`PC5`), khối `USART` (`PD0`/`PD1`), chân đọc lỗi `PD4` nối `nFAULT` (kèm điện trở kéo lên) và đường điều khiển `IN1`/`IN2` tới cầu H DRV8872DDA cấp nguồn $V_M$ và xuất `OUT1`/`OUT2` tới động cơ DC.
> - **Nguồn đề xuất:** Tự vẽ minh họa theo datasheet ATmega8L `[1]` và DRV8872 `[2]` (khung ảnh placeholder chờ bổ sung trước khi nộp).

*Hình 2.1: Sơ đồ khối ngoại vi liên quan trên vi điều khiển ATmega8L-8P và IC cầu H DRV8872DDA*

## 2.2 Nguyên lý đo tốc độ bằng Encoder quang 2 kênh và lọc số EMA

### 2.2.1 Cấu tạo tín hiệu Encoder quang tăng dần và phép đo tốc độ RPM

Bộ mã hóa vòng quay quang học tăng dần (*incremental optical rotary encoder*) gồm đĩa mã có các rãnh sáng–tối phân bố đều trên chu vi, hai cặp phát–thu quang điện đặt lệch nhau về mặt cơ học để tạo ra hai chuỗi xung vuông kênh `A` và kênh `B` lệch pha nhau $90^\circ$ điện (*quadrature signals*) `[cần nguồn: tài liệu kỹ thuật cảm biến Encoder quang tăng dần]`. Số rãnh trên một vòng quay quyết định thông số độ phân giải cơ bản **PPR** (*Pulses Per Revolution*, đơn vị: xung/vòng).

Nhờ góc lệch pha $90^\circ$, thứ tự xuất hiện sườn xung giữa kênh `A` và kênh `B` xác định trực tiếp chiều quay của trục động cơ: khi quay theo một chiều, tại thời điểm kênh `A` chuyển từ mức thấp lên mức cao (cạnh lên), kênh `B` đang ở mức logic thấp (hoặc cao tùy quy ước lắp đặt); khi quay ngược lại, tại cạnh lên kênh `A`, trạng thái logic của kênh `B` đảo ngược lại.

Phương pháp đo tần số xung trong cửa sổ thời gian cố định (*M-method*) đếm tổng số xung $N_{\text{xung}}$ thu được trong chu kỳ lấy mẫu $T_s$ (đơn vị: ms). Tốc độ quay tính theo vòng/phút (RPM) được xác định theo công thức (2.3):

$$\text{RPM} = \frac{N_{\text{xung}} \cdot 60\,000}{\text{PPR} \cdot T_s} \tag{2.3}$$

trong đó $N_{\text{xung}}$ là số xung có dấu (hoặc số xung cộng/trừ theo chiều quay) đếm được trong một chu kỳ lấy mẫu (xung), $\text{PPR}$ là số xung trên một vòng quay của Encoder (xung/vòng; hằng số `ENCODER_PPR` trong mã nguồn), $T_s$ là chu kỳ lấy mẫu đo tốc độ (ms; hằng số `ENCODER_SAMPLE_MS`), và hệ số $60\,000$ quy đổi từ đơn vị $\text{ms}$ sang phút ($1\text{ phút} = 60\,000\text{ ms}$). Kiểm tra thứ nguyên cho thấy $\frac{[\text{xung}] \cdot [\text{ms/phút}]}{[\text{xung/vòng}] \cdot [\text{ms}]} = [\text{vòng/phút}]$, hoàn toàn nhất quán.

Lựa chọn $T_s$ luôn tồn tại sự đánh đổi giữa độ phân giải và độ trễ cập nhật: $T_s$ càng lớn thì sai số lượng tử hóa $\pm 1$ xung gây sai lệch RPM càng nhỏ, nhưng thời gian đáp ứng hiển thị và điều khiển lại chậm đi. Với thông số cấu hình mặc định trong `config.h` gồm $T_s = 200\text{ ms}$ và $\text{PPR} = 330\text{ xung/vòng}$ (cần hiệu chỉnh theo động cơ lắp thực tế), độ phân giải tối thiểu ứng với $N_{\text{xung}} = 1$ xung đạt $60\,000 / (330 \times 200) \approx 0,91\text{ vòng/phút}$, đồng thời hệ thống cập nhật giá trị tốc độ 5 lần mỗi giây.

### 2.2.2 So sánh giải mã 1× cạnh lên kênh A và giải mã vuông pha 4×

Từ cùng hai chuỗi xung kênh `A` và kênh `B` lệch pha $90^\circ$, bộ giải mã trong vi điều khiển có thể khai thác theo chế độ **1×** (chỉ bắt một loại sườn trên một kênh), **2×** (bắt cả cạnh lên và cạnh xuống trên một kênh) hoặc **4× quadrature** (bắt đồng thời cả cạnh lên và cạnh xuống trên cả hai kênh `A` và `B`). Bảng 2.3 đối chiếu hai phương án thường gặp nhất là giải mã **1×** (mà firmware hiện tại của đề tài áp dụng) và giải mã **4×**.

*Bảng 2.3: So sánh giải mã Encoder 1× cạnh lên kênh A và giải mã vuông pha 4×*

| Tiêu chí so sánh | Giải mã 1× (Cạnh lên `A`, đọc mức `B`) — *Đề tài áp dụng* | Giải mã 4× (Cả hai cạnh `A` và `B`) |
| :--- | :--- | :--- |
| Ngoại vi ngắt cần dùng trên ATmega8L | 1 ngắt ngoài (`INT0` trên `PD2`) + 1 chân GPIO thường (`PD3`) `[1]` | 2 ngắt ngoài (`INT0` trên `PD2` và `INT1` trên `PD3`) cấu hình đổi trạng thái (`any logical change`) `[1]` |
| Số xung đếm trên 1 vòng quay | $1 \times \text{PPR}$ | $4 \times \text{PPR}$ |
| Độ phân giải RPM với $T_s = 200\text{ ms}$, $\text{PPR} = 330$ *(tính toán lý thuyết)* | $\approx 0,91\text{ vòng/phút}$ | $\approx 0,23\text{ vòng/phút}$ |
| Tải CPU do trình phục vụ ngắt (ISR) | Thấp (1 ngắt/chu kỳ xung) | Cao gấp 4 lần (4 ngắt/chu kỳ xung) |
| Khả năng lọc nhiễu rung tại ranh giới sườn | Nhạy hơn nếu kênh `A` nhiễu đúng sườn lên | Có thể dùng bảng chuyển trạng thái 4-bit loại bỏ chuyển đổi bất hợp lệ |

Trong mã nguồn hiện tại của đề tài, `ENC_A_PIN` (`PD2`) nối vào ngắt ngoài `INT0` cấu hình bắt **cạnh lên**, và trong trình phục vụ ngắt `ISR(INT0_vect)` vi điều khiển chỉ đọc mức logic của `ENC_B_PIN` (`PD3`) để tăng hoặc giảm bộ đếm `enc_ticks`. Dù phần cứng có thể kết nối `PD3` với chân vật lý `INT1`, phiên bản firmware này **không** kích hoạt ngắt `INT1` và **không** thực hiện giải mã 4× quadrature. Cách làm 1× giúp giảm tải ngắt trên lõi AVR 8 MHz khi động cơ quay nhanh, giữ đơn giản hàm đếm nguyên và vẫn đạt độ phân giải lý thuyết dưới 1 vòng/phút với $\text{PPR} = 330$, $T_s = 200\text{ ms}$. Nếu cần đo chính xác hơn ở vùng tốc độ rất thấp, hệ thống có thể mở rộng sang chế độ 2× hoặc 4× bằng cách kích hoạt thêm `INT1` ở giai đoạn phát triển sau. Dạng sóng điều khiển PWM và quan hệ lệch pha $90^\circ$ giữa hai kênh xung Encoder làm cơ sở cho việc giải mã chiều quay được trình bày ở Hình 2.2.

> **[VỊ TRÍ CHÈN HÌNH 2.2]**
> - **Nội dung cần thể hiện:** (a) Dạng sóng PWM tại `IN1`/`IN2` ở chu kỳ nhiệm vụ minh họa (ví dụ $D = 30\%$ và $D = 75\%$, chu kỳ $T_{\text{PWM}} = 32\,\mu\text{s}$ ứng với $f_{\text{PWM}} = 31,25\text{ kHz}$), minh họa điện áp trung bình $U_{\text{tb}}$; (b) Hai chuỗi xung vuông kênh `A` và `B` lệch pha $90^\circ$ cho trường hợp quay thuận và quay ngược, đánh dấu các thời điểm cạnh lên của kênh `A` nơi `ISR(INT0_vect)` lấy mẫu mức logic kênh `B`.
> - **Nguồn đề xuất:** Tự vẽ minh họa nguyên lý (khung ảnh placeholder chờ bổ sung trước khi nộp).

*Hình 2.2: Dạng sóng PWM điều khiển động cơ DC và xung vuông hai pha A/B từ Encoder quang*

### 2.2.3 Nguyên lý lọc số trung bình trượt hàm mũ (EMA) bằng dịch bit

Tín hiệu điện áp từ biến trở điều tốc đưa vào bộ chuyển đổi tương tự – số (ADC) thường chịu ảnh hưởng bởi nhiễu nguồn và nhiễu chuyển mạch từ tầng công suất cầu H, dẫn đến giá trị số dao động nhỏ quanh điểm đặt ngay cả khi người dùng không xoay núm. Để làm mịn tín hiệu mà không tốn nhiều bộ nhớ đệm như lọc trung bình trượt cửa sổ (*moving average*) hay tiêu tốn tài nguyên dấu phẩy động trên MCU 8-bit, đề tài sử dụng bộ lọc số trung bình trượt hàm mũ (EMA) thực thi hoàn toàn bằng phép tính số nguyên dịch bit `[cần nguồn: tài liệu xử lý tín hiệu số về bộ lọc IIR bậc một / EMA số nguyên]`.

Phương trình sai phân của bộ lọc EMA dạng dịch bit được viết như công thức (2.4):

$$y[k] = y[k-1] + \frac{x[k] - y[k-1]}{2^s} \tag{2.4}$$

trong đó $x[k]$ là mẫu ADC thô đọc được ở lần lấy mẫu thứ $k$ ($0 \le x[k] \le 1023$, đơn vị: LSb), $y[k]$ và $y[k-1]$ lần lượt là giá trị sau lọc ở bước hiện tại và bước trước đó (LSb), và $s$ là hệ số dịch bit nguyên dương (không thứ nguyên; hằng số `POT_SMOOTH_SHIFT` trong `config.h`). Viết lại công thức (2.4) dưới dạng lọc thông thấp IIR bậc một quen thuộc $y[k] = (1 - \alpha)\,y[k-1] + \alpha\,x[k]$ cho thấy hệ số trọng số tương đương là $\alpha = 2^{-s}$.

Khi chọn $s = 2$ (`POT_SMOOTH_SHIFT = 2`), hệ số làm mịn là $\alpha = 1/4 = 0,25$ và phép chia cho $2^s = 4$ được trình biên dịch chuyển thành phép dịch phải số học 2 bit. Giải pháp này chỉ yêu cầu lưu đúng một biến trạng thái $y[k-1]$, triệt tiêu hiệu quả các xung nhiễu tức thời mà vẫn giữ độ trễ đáp ứng hợp lý khi người vận hành thay đổi biến trở. Lưu ý rằng ở phép tính số nguyên, phần dư khi chia cho $2^s$ có thể làm giá trị lọc dừng lệch tối đa $(2^s - 1)$ đơn vị LSb so với $x[k]$; trong hệ thống này, vùng chết biến trở (`POT_DEADBAND_PCT = 2%`) giúp che khuất sai số làm tròn nhỏ đó ở gần ngưỡng 0%.

## 2.3 Kiến trúc vi điều khiển ATmega8L-8P

ATmega8L-8P là vi điều khiển 8-bit thuộc họ AVR của Atmel (nay thuộc Microchip Technology), hoạt động theo kiến trúc tập lệnh rút gọn (RISC) với kiến trúc Harvard tách riêng bus lệnh và bus dữ liệu `[1]`. Lõi AVR tích hợp 130 lệnh, trong đó đa số lệnh thực thi trong một chu kỳ xung nhịp kết hợp 32 thanh ghi làm việc đa dụng 8-bit `[1]`.

Khác với phiên bản tiêu chuẩn ATmega8 (chỉ định hoạt động ở $4,5\text{–}5,5\text{ V}$ với xung nhịp $0\text{–}16\text{ MHz}$), hậu tố **`L`** trên **ATmega8L-8P** chỉ phiên bản điện áp thấp hoạt động ổn định trong dải $V_{CC} = 2,7\text{–}5,5\text{ V}$ với tần số tối đa **8 MHz**; hậu tố **`P`** chỉ kiểu đóng gói cắm lỗ hai hàng chân PDIP-28 (thuận tiện cho lắp ráp, thay thế và gỡ lỗi đồ án) `[1]`. Ở mức nguồn logic 5 V của bo mạch, việc giữ đúng giới hạn tần số $f_{\text{CPU}} = 8\text{ MHz}$ đảm bảo vi điều khiển vận hành đúng đặc tả nhà sản xuất.

Tài nguyên bộ nhớ trong của ATmega8L-8P khá hạn chế so với các dòng MCU 32-bit hiện đại `[1]`:

- **Bộ nhớ chương trình Flash (ISP):** **8 KB** (cho phép nạp lại trong mạch qua giao diện ISP; phần khả dụng thực tế cho mã ứng dụng sau khi trừ bộ nạp khởi động *bootloader* MiniCore là 7680 B).
- **Bộ nhớ dữ liệu tĩnh SRAM:** **1 KB** (1024 B) dùng chung cho biến toàn cục, vùng đệm giao tiếp và ngăn xếp (*stack*) gọi hàm/ngắt.
- **Bộ nhớ bất biến EEPROM:** **512 B** (hỗ trợ lưu thông số cấu hình khi mất nguồn).

Chính giới hạn 7680 B Flash ứng dụng và 1024 B SRAM chi phối trực tiếp thiết kế phần mềm ở Chương 3: firmware phải dùng kiểu số nguyên, tránh đối tượng cấp phát động `String`, tránh thư viện dấu phẩy động (`float`/`double`), đưa chuỗi hằng vào Flash và viết trình điều khiển ngoại vi ở mức thanh ghi thay vì dựa vào các thư viện Arduino nặng nề.

Trên kiểu đóng gói PDIP-28, ATmega8L-8P cung cấp **23 chân I/O** lập trình được cùng tập ngoại vi đáp ứng trọn vẹn bài toán điều khiển và giám sát động cơ DC `[1]`:

- **Hệ thống bộ hẹn giờ/bộ đếm (Timer/Counter):** Hai bộ 8-bit (`Timer0`, `Timer2`) và **một bộ 16-bit (`Timer1`)** hỗ trợ prescaler, so sánh đầu ra (*output compare*) và bắt xung (*input capture*), cung cấp tổng cộng 3 kênh PWM phần cứng. Đề tài sử dụng `Timer1` với hai kênh `OC1A` (`PB1`) và `OC1B` (`PB2`) ở chế độ Fast PWM 8-bit để xuất cặp tín hiệu kích đồng bộ và cùng tần số 31,25 kHz cho `IN1`/`IN2` của DRV8872DDA.
- **Bộ chuyển đổi tương tự – số (ADC):** Phiên bản PDIP-28 hỗ trợ **6 kênh ADC độ phân giải 10-bit** (bản TQFP/QFN có 8 kênh) `[1]`. Kênh `ADC0` (`PC0`) với điện áp tham chiếu `AVcc` đọc vị trí biến trở điều tốc (0–1023 mức LSb). Lưu ý theo datasheet ATmega8L `[1]`, để giữ độ chính xác 10-bit cần chọn prescaler ADC sao cho xung nhịp ADC nằm trong dải $50\text{–}200\text{ kHz}$; với $f_{\text{CPU}} = 8\text{ MHz}$ và bộ chia `clk/128`, tần số ADC đạt $62,5\text{ kHz}$ đúng trong dải khuyến nghị.
- **Ngắt ngoài (`INT0`, `INT1`):** Hai chân ngắt ngoài chuyên dụng đặt tại `PD2` (`INT0`) và `PD3` (`INT1`), cho phép cấu hình kích hoạt theo mức thấp, đổi trạng thái logic, cạnh xuống hoặc cạnh lên `[1]`. Đề tài dùng `INT0` ở chế độ cạnh lên để đếm xung Encoder tức thời mà không bỏ sót xung khi vòng lặp chính đang cập nhật LCD hoặc UART.
- **Ngoại vi giao tiếp nối tiếp:** Tích hợp sẵn bộ **USART** (lưu ý ATmega8L chỉ có **một** bộ USART lập trình được, không đánh số `USART0` như trên ATmega328P) `[1]`, giao diện **TWI** tương thích chuẩn I2C `[1]`, và giao diện nối tiếp đồng bộ **SPI** (dùng nạp chương trình ISP). Ngoài ra chip còn có Watchdog Timer, bộ so sánh tương tự (*Analog Comparator*) và 5 chế độ tiết kiệm năng lượng (ngủ).

## 2.4 Các giao thức truyền thông nối tiếp

### 2.4.1 Giao tiếp hai dây I2C / TWI (Standard-mode 100 kHz)

I2C (*Inter-Integrated Circuit*) là bus truyền thông nối tiếp đồng bộ hai dây gồm đường dữ liệu `SDA` và đường xung nhịp `SCL`, cả hai đều có cấu trúc cực thu hở hoặc máng hở (*open-drain*) đòi hỏi điện trở kéo lên nguồn dương $V_{DD}$ `[12]`. Theo tài liệu đặc tả *I2C-bus specification and user manual* `UM10204` Rev. 7.0 (10/2021) của NXP Semiconductors, thuật ngữ truyền thống *master/slave* đã được đổi thành *controller/target* `[12]`. Trên ATmega8L-8P, ngoại vi tương thích I2C được gọi là **TWI** (*Two-Wire Interface*) bố trí trên hai chân `PC4` (`SDA`) và `PC5` (`SCL`) `[1]`.

Ở chế độ tiêu chuẩn (*Standard-mode*, tối đa 100 kHz), controller tạo xung nhịp trên `SCL` và quản lý trình tự `START`, byte địa chỉ 7-bit kèm bit đọc/ghi (`R/W`), các byte dữ liệu kèm bit xác nhận (`ACK`/`NACK`), và điều kiện `STOP` `[12]`. Trên ATmega8L, tần số xung nhịp $f_{\text{SCL}}$ ở chế độ điều khiển (*Controller/Master*) được xác định theo công thức (2.5) `[1]`:

$$f_{\text{SCL}} = \frac{f_{\text{CPU}}}{16 + 2 \cdot \text{TWBR} \cdot 4^{\text{TWPS}}} \tag{2.5}$$

trong đó $\text{TWBR}$ là giá trị thanh ghi tốc độ bit 8-bit ($0 \dots 255$), và $\text{TWPS}$ là giá trị 2 bit chọn bộ chia tần trong thanh ghi trạng thái `TWSR` ($\text{TWPS} \in \{0, 1, 2, 3\}$, tương ứng hệ số chia $1, 4, 16, 64$). Với $f_{\text{CPU}} = 8\,000\,000\text{ Hz}$, đặt `TWBR = 32` và `TWPS = 0` (`TWSR = 0`), tần số xung nhịp tính được là:

$$f_{\text{SCL}} = \frac{8\,000\,000}{16 + 2 \cdot 32 \cdot 4^0} = \frac{8\,000\,000}{80} = 100\,000\text{ Hz} = 100\text{ kHz}$$

Giá trị này khớp đúng tốc độ tối đa *Standard-mode* của bộ mở rộng I/O PCF8574T `[3]`, `[4]` và quy định trong `UM10204` `[12]`.

Do các ngõ ra trên bus có dạng hở máng, giá trị điện trở kéo lên $R_p$ gắn lên `SDA` và `SCL` phải nằm trong khoảng giới hạn dưới (đảm bảo ngõ ra thiết bị kéo được điện áp xuống mức thấp hợp lệ $V_{OL(\max)}$ mà không vượt quá dòng kéo $I_{OL}$) và giới hạn trên (đảm bảo thời gian sườn lên $t_r$ không vượt quy chuẩn do phải nạp điện dung ký sinh của bus $C_b$). Theo mục 7.1 của NXP `UM10204` Rev. 7.0 `[12]`, hai biên này được xác định bởi công thức (2.6):

$$R_{p(\min)} = \frac{V_{DD(\max)} - V_{OL(\max)}}{I_{OL}}, \qquad R_{p(\max)} = \frac{t_r}{0,8473 \cdot C_b} \tag{2.6}$$

trong đó $V_{DD(\max)}$ là điện áp nguồn kéo lên lớn nhất (V), $V_{OL(\max)}$ là ngưỡng điện áp mức thấp tối đa (V), $I_{OL}$ là dòng kéo xuống định mức (A), $t_r$ là thời gian sườn lên tối đa của tín hiệu (s), và $C_b$ là tổng điện dung ký sinh của đường bus gồm đường mạch PCB và tụ ngõ vào các IC (F). Theo `UM10204` `[12]` cho *Standard-mode* (100 kHz), các thông số chuẩn là $V_{OL(\max)} = 0,4\text{ V}$, $I_{OL(\min)} = 3\text{ mA}$, $t_{r(\max)} = 1000\text{ ns}$ và $C_{b(\max)} = 400\text{ pF}$.

Thay số tại nguồn logic $V_{DD} = 5\text{ V}$ thu được $R_{p(\min)} = (5 - 0,4) / 0,003 \approx 1,53\text{ k}\Omega$. Với tải điện dung kịch trần $C_b = 400\text{ pF}$, giới hạn trên là $R_{p(\max)} = 1000 \times 10^{-9} / (0,8473 \times 400 \times 10^{-12}) \approx 2,95\text{ k}\Omega$. Trong thực tế bo mạch ngắn chỉ nối một thiết bị PCF8574T nên điện dung bus thường nhỏ hơn nhiều (ví dụ $C_b \le 100\text{ pF}$ tương ứng $R_{p(\max)} \approx 11,8\text{ k}\Omega$, hoặc $C_b \le 250\text{ pF}$ tương ứng $R_{p(\max)} \approx 4,72\text{ k}\Omega$); do đó cặp điện trở kéo lên phổ biến $4,7\text{ k}\Omega$ đảm bảo an toàn sườn lên khi $C_b \le 250\text{ pF}$ đồng thời giảm dòng tiêu thụ tĩnh so với $1,5\text{–}2,2\text{ k}\Omega$ `[12]`.

Ngoài ra, khi điều khiển TWI ở mức thanh ghi trực tiếp trên ATmega8L, việc chờ cờ hoàn thành `TWINT` vô điều kiện có thể khiến vi điều khiển bị treo vĩnh viễn nếu bus I2C gặp sự cố tuột dây, chập `SDA`/`SCL` hoặc mất nguồn LCD. Do đó firmware cần kèm biến đếm thoát vòng chờ (*timeout*) khi thao tác trên thanh ghi `TWCR`.

### 2.4.2 Giao tiếp nối tiếp không đồng bộ UART qua ngoại vi USART

Ngoại vi **USART** (*Universal Synchronous and Asynchronous Receiver-Transmitter*) của ATmega8L-8P hỗ trợ truyền thông đồng bộ lẫn không đồng bộ trên hai chân `PD0` (`RXD`) và `PD1` (`TXD`) `[1]`. Đề tài khai thác chế độ không đồng bộ (**UART**) để thiết lập giao diện dòng lệnh giám sát và điều khiển (UART CLI) kết nối máy tính qua bộ chuyển USB-UART.

Trong chế độ không đồng bộ, hai bên phát và thu không dùng chung đường xung nhịp mà thống nhất trước tốc độ bit (*baud rate*) cùng định dạng khung truyền. Cấu hình **9600 bps, 8N1** gồm 1 bit khởi đầu (*start bit*, mức thấp), 8 bit dữ liệu truyền bit thấp trước (*LSB first*), không có bit chẵn lẻ (*No parity*) và 1 bit dừng (*stop bit*, mức cao) — tổng cộng 10 bit cho mỗi ký tự truyền đi, tương đương thông lượng tối đa 960 ký tự/giây `[1]`.

Ở chế độ tốc độ thường (`U2X = 0`), mỗi bit dữ liệu được lấy mẫu 16 lần bởi bộ tạo xung baud. Theo datasheet ATmega8/ATmega8L `[1]`, mối liên hệ giữa tốc độ Baud và giá trị thanh ghi 12-bit `UBRR` (`UBRRH`:`UBRRL`) tuân theo công thức (2.7):

$$\text{BAUD} = \frac{f_{\text{CPU}}}{16 \cdot (\text{UBRR} + 1)} \quad \Longleftrightarrow \quad \text{UBRR} = \frac{f_{\text{CPU}}}{16 \cdot \text{BAUD}} - 1 \tag{2.7}$$

trong đó $f_{\text{CPU}}$ là tần số xung nhịp hệ thống (Hz), $\text{BAUD}$ là tốc độ truyền mong muốn (bps), và $\text{UBRR}$ là số nguyên không âm nạp vào cặp thanh ghi `UBRRH`/`UBRRL`. Với $f_{\text{CPU}} = 8\,000\,000\text{ Hz}$ và $\text{BAUD} = 9600\text{ bps}$, giá trị tính toán lý thuyết là $\text{UBRR} = 8\,000\,000 / (16 \times 9600) - 1 \approx 51,08$. Làm tròn xuống số nguyên gần nhất thu được `UBRRH = 0`, `UBRRL = 51`.

Tốc độ Baud thực tế sinh ra trên đường truyền bằng $8\,000\,000 / (16 \times 52) \approx 9615,38\text{ bps}$, cho sai số tương đối là $(9615,38 - 9600) / 9600 \times 100\% \approx +0,16\%$. Sai số này rất nhỏ so với giới hạn chịu sai lệch xung nhịp của khung UART 8N1, nên đảm bảo truyền nhận ổn định giữa vi điều khiển và máy tính khi sử dụng dao động ổn định `[1]`.

## 2.5 Tổng quan các linh kiện chính của hệ thống

Hệ thống phần cứng được cấu thành từ bảy nhóm linh kiện tích cực và hiển thị cốt lõi gồm: vi điều khiển ATmega8L-8P, IC cầu H DRV8872DDA, IC mở rộng I/O qua I2C PCF8574T, màn hình LCD ký tự 16×2 (WC1602A / bộ điều khiển tương thích HD44780U), IC ổn áp tuyến tính LM7805, đi-ốt Schottky SS34 và transistor NPN SS8050. Bảng 2.4 tổng hợp các thông số kỹ thuật đã kiểm chứng theo datasheet nhà sản xuất cùng các điểm cần lưu ý hoặc xác minh trong thiết kế.

*Bảng 2.4: Tổng hợp thông số kỹ thuật và lưu ý thiết kế các linh kiện chính*

| Linh kiện | Chức năng chính | Thông số kỹ thuật đã kiểm chứng | Kiểu đóng gói / Lưu ý thiết kế | Nguồn |
| :--- | :--- | :--- | :--- | :--- |
| **ATmega8L-8P** *(Microchip / Atmel)* | Vi điều khiển trung tâm | AVR RISC 8-bit; 8 KB Flash, 1 KB SRAM, 512 B EEPROM; $V_{CC} = 2,7\text{–}5,5\text{ V}$; $f_{\max} = 8\text{ MHz}$; 23 chân I/O; 6 kênh ADC 10-bit; Timer1 16-bit; USART, TWI, SPI, `INT0`/`INT1`. | PDIP-28; giới hạn xung nhịp tối đa 8 MHz đối với biến thể `L`. | `[1]` |
| **DRV8872DDA** *(Texas Instruments)* | IC cầu H điều khiển động cơ DC | $V_M = 6,5\text{–}45\text{ V}$; dòng đỉnh 3,6 A (liên tục ~2 A RMS `[cần xác minh: bản PDF SLVSCZ0C]`); PWM đến 100 kHz; chân báo lỗi `nFAULT` hở máng active-LOW; tích hợp UVLO, OCP, TSD. | HTSOP-8 có PowerPAD; bắt buộc hàn đệm tản nhiệt xuống vùng đồng GND kèm via tản nhiệt. | `[2]` |
| **PCF8574T** *(NXP / TI)* | Mở rộng 8-bit I/O I2C cho LCD | I2C Standard-mode tối đa 100 kHz; $V_{DD} = 2,5\text{–}6,0\text{ V}$; dòng kéo xuống tối đa 25 mA/chân (80 mA toàn gói); địa chỉ 7-bit `0x20`–`0x27` (`0x20` khi `A2=A1=A0=0`). | SO16 / SOIC-16W (pitch 1,27 mm); lưu ý khác biệt tiền tố địa chỉ với bản `PCF8574A` (`0x38`–`0x3F`). | `[3]`, `[4]` |
| **LM7805** *(TI / onsemi)* | Ổn áp tuyến tính nguồn logic +5 V | Ngõ ra +5 V ($4,8\text{–}5,2\text{ V}$ @ $25\,^\circ\text{C}$); $V_{IN(\max)} = 35\text{ V}$; sụt áp rơi $V_{\text{dropout}} \approx 2,0\text{ V}$ typ. (@ $I_O = 1\text{ A}$); dòng tối đa 1,5 A (TI) / 1,0 A tối thiểu (onsemi); tích hợp bảo vệ quá nhiệt và ngắn mạch. | TO-220; cần $V_{IN} \ge 7\text{ V}$; đặt tụ $C_{IN} \ge 0,33\,\mu\text{F}$ và $C_O \approx 0,1\,\mu\text{F}$; chọn biên an toàn dòng tải $\le 1,0\text{ A}$. | `[5]`, `[6]` |
| **WC1602A / HD44780U** *(Hitachi / Winstar)* | Hiển thị thông số tại chỗ (16×2 ký tự) | $V_{DD} = 5,0\text{ V}$ typ. ($4,5\text{–}5,5\text{ V}$); $I_{DD} = 1,2\text{ mA}$ typ.; giao tiếp 4-bit (lệnh `0x28`, `0x0C`, `0x06`, `0x01`); địa chỉ DDRAM dòng 1 `0x80`, dòng 2 `0xC0`. | Module tham chiếu WH1602A (ST7066U tương thích HD44780U); `[cần xác minh: datasheet riêng WC1602A cho thông số dòng/áp đèn nền LED]`. | `[7]`, `[8]` |
| **SS34** *(Diode Schottky)* | Bảo vệ ngược cực / dập điện áp rơi thấp | $V_{RRM} = 40\text{ V}$; $V_{RMS} = 28\text{ V}$; $I_{F(AV)} = 3,0\text{ A}$; $I_{FSM} = 80\text{–}100\text{ A}$ (8,3 ms); $V_F \le 0,50\text{ V}$ (@ $3,0\text{ A}, 25\,^\circ\text{C}$, Vishay/onsemi; bản thương mại SMA thường $0,50\text{–}0,55\text{ V}$). | **Lưu ý gói:** PCB dùng footprint `D_SMA` (DO-214AC) trong khi Vishay `88751` đóng gói SMC (DO-214AB); `[cần xác minh: hãng sản xuất thực tế lắp trên mạch]`. | `[9]`, `[10]` |
| **SS8050** *(Transistor NPN)* | Khóa đóng cắt phía thấp (điều khiển đèn nền LCD) | $V_{CEO} = 25\text{ V}$; $V_{CBO} = 40\text{ V}$; $V_{EBO} = 5\text{ V}$; $I_C = 1,5\text{ A}$; $P_C = 300\text{ mW}$; $f_T = 100\text{ MHz}$ typ.; $V_{CE(\text{sat})} \le 0,5\text{ V}$ (@ $I_C = 500\text{ mA}, I_B = 50\text{ mA}$); $h_{FE}$ nhóm L/H/J từ 120–400. | SOT-23 (mã in thường gặp `Y1`, thứ tự chân 1-B, 2-E, 3-C); `[cần xác minh: nhà sản xuất và datasheet chính thức lắp trên mạch]`. | `[11]` |

Tóm lại, bảy nhóm linh kiện trong Bảng 2.4 đáp ứng đủ chức năng điều khiển, giám sát, hiển thị và bảo vệ mà vẫn giữ gọn phần cứng trên mạch in hai lớp. Ba ràng buộc kỹ thuật cần đặc biệt lưu ý khi chuyển sang thiết kế mạch nguyên lý và PCB ở Chương 3 gồm:

**Thứ nhất, tổn hao nhiệt và biên an toàn dòng của IC ổn áp `LM7805`.** Do là bộ ổn áp tuyến tính, phần chênh lệch điện áp giữa ngõ vào và ngõ ra chuyển hóa hoàn toàn thành nhiệt năng theo công thức (2.8) `[5]`, `[6]`:

$$P_d = (V_{in} - V_{out}) \cdot I_{\text{load}} \approx (V_{in} - 5) \cdot I_{\text{load}} \tag{2.8}$$

trong đó $P_d$ là công suất nhiệt tiêu tán trên `LM7805` (W), $V_{in}$ là điện áp nguồn cấp vào chân `IN` sau mạch chỉnh lưu/chống ngược cực (V), $V_{out} = 5\text{ V}$ là điện áp ngõ ra ổn áp (V), và $I_{\text{load}}$ là tổng dòng tiêu thụ trên nhánh logic 5 V (A). Vì tài liệu của TI công bố giới hạn dòng 1,5 A (khi đủ tản nhiệt) `[5]` còn onsemi chỉ đảm bảo mức tối thiểu 1,0 A `[6]`, thiết kế nên giữ biên an toàn dòng tải nhánh 5 V **không vượt quá 1,0 A** khi chưa cố định nhà sản xuất. Do thiếu giá trị nguồn đầu vào và tổng dòng tiêu thụ đo thực tế, báo cáo chưa thay số cụ thể để kết luận có cần cánh tản nhiệt rời hay không [cần số liệu: điện áp V_in (V) và dòng tải cực đại I_load (A) của nhánh 5 V].

**Thứ hai, khác biệt kiểu đóng gói và sụt áp thuận của đi-ốt Schottky `SS34`.** Khi mắc nối tiếp bảo vệ ngược cực, công suất tổn hao dẫn thuận xác định theo công thức (2.9) `[9]`, `[10]`:

$$P_D = V_F \cdot I_{\text{load}} \tag{2.9}$$

trong đó $V_F$ là điện áp rơi thuận của đi-ốt (V) và $I_{\text{load}}$ là dòng điện trung bình chạy qua đi-ốt (A). Ưu thế $V_F \le 0,50\text{–}0,55\text{ V}$ của đi-ốt Schottky so với khoảng 0,7–1,0 V ở đi-ốt chỉnh lưu silic thông thường giúp giảm đáng kể nhiệt phát sinh `[9]`, `[10]`. Tuy nhiên, cần kiểm tra chặt chẽ trước khi đặt linh kiện vì mã `SS34` chính hãng Vishay (`88751`) sử dụng gói **SMC (DO-214AB)** `[9]`, lớn hơn dấu chân `Diode_SMD:D_SMA` (DO-214AC) đã bố trí trên file `hardware/hardware.kicad_pcb`; chỉ các biến thể `SS34`/`SX34` thương mại đóng gói **SMA** (tham chiếu Panjit `SX34` `[10]`) mới lắp vừa trực tiếp footprint hiện tại.

**Thứ ba, giao tiếp 4-bit và điều khiển đèn nền LCD 16×2 qua `PCF8574T` và `SS8050`.** Để tiết kiệm chân vi điều khiển, module LCD tương thích `HD44780U` được điều khiển ở chế độ 4-bit thông qua 8 ngõ `P0`–`P7` của `PCF8574T`. Theo quy trình khởi tạo chuẩn của `HD44780U` `[7]`, hệ thống phải chờ hơn 40 ms sau khi $V_{CC}$ tăng lên 2,7 V (hoặc hơn 15 ms nếu đạt 4,5 V), gửi liên tiếp nibble cao `0x3` ba lần (kèm độ trễ $>4,1\text{ ms}$ và $>100\,\mu\text{s}$), gửi `0x2` để vào chế độ 4-bit, sau đó cấu hình các lệnh `0x28` (4-bit, 2 dòng, ma trận $5 \times 8$), `0x0C` (bật hiển thị, tắt con trỏ), `0x06` (tự tăng con trỏ) và `0x01` (xóa màn hình). Riêng transistor NPN `SS8050` (SOT-23, $I_C = 1,5\text{ A}$, $P_C = 300\text{ mW}$) đóng vai trò khóa đóng cắt phía thấp (*low-side switch*) cho đèn nền LED; vì dòng đèn nền điển hình chỉ ở mức vài chục mA, tổn hao bão hòa $V_{CE(\text{sat})} \times I_C$ nhỏ hơn nhiều so với giới hạn 300 mW của gói SOT-23 `[11]`.

---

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

---

# CHƯƠNG 4: TRIỂN KHAI, KIỂM THỬ VÀ ĐÁNH GIÁ KẾT QUẢ

Chương này tách bạch hai nhóm thông tin để đảm bảo tính trung thực kỹ thuật: (i) các kết quả đã kiểm chứng trực tiếp từ cấu hình dự án, quá trình biên dịch firmware và kiểm tra tĩnh mã nguồn; (ii) các kịch bản kiểm thử và khung bảng đo thực nghiệm đang chờ thực hiện trên phần cứng đã hàn lắp. Toàn bộ giá trị đo lường chưa thực hiện được gắn thẻ `[cần số liệu: ...]` và tuyệt đối không nội suy hay ước lượng thay cho kết quả đo thực tế.

---

## 4.1 Môi trường xây dựng và kết quả biên dịch phần mềm

Phần mềm điều khiển (firmware) của hệ thống được xây dựng bằng hệ sinh thái PlatformIO (`platform = atmelavr`, `framework = arduino`) kết hợp lõi `MiniCore` (`board = ATmega8`, `board_build.variant = standard`) theo tệp cấu hình `firmware/platformio.ini`. Vi điều khiển ATmega8L-8P được thiết lập chạy ở xung nhịp ngoài $f_{\text{CPU}} = 8\text{ MHz}$ (`board_build.f_cpu = 8000000L`), phù hợp với thạch anh `Y1` ($8\text{ MHz}$) trên mạch in (PCB) và giới hạn điện áp – tần số của biến thể `L` [1]. Việc nạp chương trình thực hiện thông qua `avrdude` với giao thức `stk500v1`, tốc độ truyền `19200 bps` qua cổng nối tiếp `COM15` (cờ lệnh `-patmega8 -cstk500v1 -P$UPLOAD_PORT -b19200`). Về phía phần cứng, thiết kế PCB hai lớp kích thước 85,00 mm × 85,68 mm gồm 44 dấu chân linh kiện (footprints), 415 đường mạch (tracks) và 64 lỗ xuyên (vias) đã được xuất thành gói sản xuất Gerber tại `hardware/HuyThuan_Gerber/HuyThuan.zip`.

Quá trình biên dịch được thực hiện bằng lệnh `pio.exe run -d firmware` và kết thúc với trạng thái `SUCCESS` (mã thoát `0`). Bảng 4.1 tổng hợp mức sử dụng tài nguyên bộ nhớ và các chỉ tiêu kiểm tra tĩnh mã nguồn trên ATmega8L-8P.

*Bảng 4.1: Kết quả biên dịch firmware và kiểm tra tài nguyên trên ATmega8L-8P*

| Chỉ tiêu đánh giá | Kết quả đạt được | Giới hạn trên ATmega8L-8P | Tỷ lệ sử dụng | Đánh giá / Ghi chú |
| :--- | :---: | :---: | :---: | :--- |
| Bộ nhớ Flash ứng dụng | 4068 B | 7680 B *(sau bootloader MiniCore)* | 53,0% | Còn trống 3612 B (47,0%) |
| Bộ nhớ SRAM tĩnh | 156 B | 1024 B | 15,2% | Còn trống 868 B (84,8%) |
| Trạng thái biên dịch | `SUCCESS` (exit code `0`) | — | — | Không có lỗi biên dịch hoặc liên kết |
| Số cảnh báo trình biên dịch | 0 | 0 (mục tiêu) | — | Sạch cảnh báo (`zero warnings`) |
| Kiểm tra token `String` | Không phát hiện | Cấm sử dụng | — | Tránh phân mảnh heap trên 1024 B SRAM |
| Kiểm tra kiểu `float`, `double` | Không phát hiện | Cấm sử dụng | — | Toàn bộ tính toán dùng số nguyên |
| Kiểm tra thư viện `<Wire.h>` | Không phát hiện | Cấm sử dụng | — | Tự triển khai TWI mức thanh ghi kèm timeout |

Mức chiếm dụng 53,0% Flash và 15,2% SRAM cho thấy hướng thiết kế trình điều khiển mức thanh ghi (register-level driver), kết hợp lưu chuỗi hằng trong Flash (`PROGMEM`/`PSTR`) và lọc số nguyên bằng phép dịch bit, mang lại hiệu quả rõ rệt về tài nguyên. Để trực quan hóa phần dung lượng đã sử dụng so với khoảng dư còn lại, Hình 4.1 minh họa phân bổ bộ nhớ Flash và SRAM của bản firmware sau biên dịch.

![Biểu đồ phân bổ tài nguyên bộ nhớ Flash và SRAM trên ATmega8L-8P](figures/fig_04_memory_usage.png)

*Hình 4.1: Biểu đồ phân bổ tài nguyên bộ nhớ Flash và SRAM trên ATmega8L-8P (dữ liệu từ kết quả biên dịch PlatformIO/MiniCore).*

Từ Hình 4.1, phần bộ nhớ còn trống đạt 3612 B Flash và 868 B SRAM. Dư địa SRAM lớn giúp bảo đảm an toàn cho ngăn xếp (stack) khi xảy ra ngắt ngoài `INT0` lồng trong lúc vòng lặp `loop()` xử lý giao tiếp TWI hoặc phân tích chuỗi lệnh UART, đồng thời chừa đủ không gian để mở rộng thêm bộ điều khiển vòng kín PID và chức năng lưu tham số vào EEPROM nội 512 B [1].

---

## 4.2 Kịch bản kiểm thử các phân hệ

Do bo mạch thực tế chưa được đo đạc và ghi nhận số liệu, đề tài thiết lập bộ 11 ca kiểm thử chức năng có mã từ `TC01` đến `TC11` nhằm kiểm chứng tuần tự từng phân hệ từ tầng nguồn đến giao tiếp và bảo vệ lỗi. Quy trình kiểm thử yêu cầu tách rời tải động cơ ở bước đầu (`TC01`), sau đó mới kiểm tra dạng sóng điều khiển, logic trạng thái, đo phản hồi và tình huống sự cố. Bảng 4.2 liệt kê đầy đủ mục tiêu, thao tác, tiêu chí đạt và ô ghi nhận kết quả thực nghiệm cho từng ca kiểm thử.

*Bảng 4.2: Kịch bản kiểm thử chức năng các phân hệ phần cứng và phần mềm*

| Mã TC | Phân hệ / Hạng mục | Thao tác thực hiện và điều kiện kiểm tra | Tiêu chí đạt (PASS) | Kết quả thực nghiệm |
| :---: | :--- | :--- | :--- | :--- |
| **TC01** | Khối nguồn và ổn áp `+5 V` | Chưa lắp tải động cơ; cấp nguồn DC vào domino `J4` đúng cực tính `[cần số liệu: điện áp nguồn cấp V_in, V]`; đo điện áp sau diode `D5` và đầu ra `U2` (`LM7805`) bằng đồng hồ vạn năng. | Điện áp nhánh logic ổn định trong dải 4,8–5,2 V [5], [6]; không nóng bất thường, không sụt áp khi nạp code qua `J5`. | `[cần số liệu: V_in, V_out 5 V thực tế và PASS/FAIL]` |
| **TC02** | Trạng thái khởi động mặc định | Bật nguồn với biến trở `RV1` ở vị trí bất kỳ (> 0%); quan sát LCD `DS1` và bản tin đầu tiên trên cổng UART (9600 bps, 8N1). | Hệ thống ở `MODE_POT`, `pot_dir = DIR_STOP` (`DIR=STP`, `PWM=0%`), `log_enabled = 1`; xuất menu trợ giúp UART; động cơ không tự quay. | `[cần số liệu: log khởi động thực tế và PASS/FAIL]` |
| **TC03** | Điều chế PWM thuận/ngược và tăng/giảm tốc mượt | Tại `MODE_BTN`, gửi `V 100`, chờ ổn định rồi gửi `V -100` và `S`; đo đồng thời chân `PB1` (`OC1A`) và `PB2` (`OC1B`) bằng dao động ký. | Tần số PWM đạt xấp xỉ 31,25 kHz; chỉ một kênh phát PWM tương ứng chiều quay, kênh còn lại mức thấp; thời gian tăng 0–100% khoảng 2,5 s (bước 2% mỗi 50 ms); lệnh `S` đưa cả hai ngõ về thả trôi (coast). | `[cần số liệu: tần số PWM, thời gian ramp đo thực tế và PASS/FAIL]` |
| **TC04** | Chuyển chế độ bằng giữ nút `STOP` và lệnh `M` | Đang cho động cơ quay ở `MODE_POT` tại một mức chu kỳ nhiệm vụ cố định; nhấn giữ nút `Stop1` (`PD6`) đủ 1500 ms (hoặc gửi UART `M`); lặp lại thao tác để quay về chế độ cũ. | Chế độ đổi qua lại giữa `MODE_POT` và `MODE_BTN`, xuất sự kiện `MODE BTN` hoặc `MODE POT` trên UART; giá trị `out` được bảo toàn (bumpless transfer), động cơ không bị giật về 0%. | `[cần số liệu: thời gian giữ nút kích hoạt, độ ổn định tốc độ khi chuyển và PASS/FAIL]` |
| **TC05** | Điều khiển tốc độ bằng lệnh UART `V <n>` | Đang ở `MODE_POT`; lần lượt gửi `V 30`, `V 80`, `V -50`, `V 120` (vượt ngưỡng) và `V abc` (sai cú pháp) qua giao diện dòng lệnh UART. | Lệnh `V <n>` hợp lệ tự động chuyển hệ thống sang `MODE_BTN`; `V 120` được kẹp giới hạn về `100%`; `V abc` bị bỏ qua không gây thay đổi trạng thái hay treo chương trình. | `[cần số liệu: phản hồi UART từng lệnh và PASS/FAIL]` |
| **TC06** | Đo tốc độ bộ mã hóa vòng quay (Encoder) và đổi dấu | Cho động cơ quay ổn định chiều thuận rồi đổi chiều ngược ở cùng mức PWM; so sánh trị số và dấu `RPM` hiển thị trên LCD/UART với đồng hồ đo tốc độ tham chiếu (tachometer). | Trị số tốc độ ổn định theo cửa sổ 200 ms; chiều thuận và ngược cho hai dấu trái ngược nhau; nếu ngược quy ước dấu, đổi `ENCODER_INVERT_DIR = 1` sẽ đảo đúng dấu. | `[cần số liệu: RPM hiển thị so với chuẩn hai chiều và PASS/FAIL]` |
| **TC07** | Hiển thị LCD 16×2 I2C không nhấp nháy | Giữ nguyên chế độ, chiều quay và mức PWM ổn định trong 30 s; quan sát màn hình `WC1602A` (`0x20`) và đo xung trên đường `SCL`/`SDA` (nếu có dao động ký). | Hiển thị đúng hai dòng `M:... D:... ...%` và `SPD: ±.... RPM`; màn hình không nhấp nháy nhờ cơ chế đối chiếu khung nhớ đệm (`prev0`/`prev1`) chỉ ghi I2C khi nội dung đổi. | `[cần số liệu: nhận xét hiển thị, lưu lượng SCL thực tế và PASS/FAIL]` |
| **TC08** | Xuất telemetry định kỳ UART 500 ms | Mở Serial Terminal 9600 bps, 8N1 trong 10 s; sau đó gửi lệnh `L` để tắt log, chờ 5 s, rồi gửi `L` lần nữa để bật lại. | Xuất đều đặn mỗi 500 ms dòng `MODE=... DIR=... PWM=...% RPM=... FLT=...`; lệnh `L` bật/tắt đúng mà không ảnh hưởng vòng điều khiển PWM. | `[cần số liệu: khoảng thời gian giữa các bản tin đo thực tế và PASS/FAIL]` |
| **TC09** | Bảo vệ lỗi phần cứng `~FAULT` và phục hồi | Giả lập kéo chân `~FAULT` (`PD4`) xuống mức thấp (hoặc kích hoạt điều kiện sụt áp `UVLO` của DRV8872DDA [2]); thử gửi lệnh `F`, `V 50` và lệnh xóa lỗi `C` khi `~FAULT` còn thấp; sau đó nhả `~FAULT` về mức cao và gửi `C` hoặc nhấn ngắn `STOP`. | Khi `~FAULT` mức thấp: động cơ ngắt tức thì (`out = 0`), chốt `FLT=1`, LCD hiển thị `D:FLT`, từ chối `F`/`V 50` bằng thông báo `IGNORED`, không xóa lỗi khi chân còn thấp; chỉ phục hồi (`FAULT CLEARED`) khi `~FAULT` đã trở về mức cao và nhận `C` hoặc nhấn ngắn `STOP`. | `[cần số liệu: thời gian đáp ứng ngắt lỗi, log phục hồi và PASS/FAIL]` |
| **TC10** | Khả năng chống treo khi ngắt kết nối LCD I2C | Khi hệ thống đang chạy, rút kết nối module LCD/PCF8574T hoặc chập nhẹ đường truyền I2C rồi bấm các nút nhấn và gửi lệnh UART `S`, `V 40`. | Vòng lặp `loop()` không bị treo nhờ cơ chế thoát chờ `TWI_TIMEOUT_LOOPS = 2000`; điều khiển động cơ, đọc nút nhấn và truyền thông UART vẫn phản hồi bình thường. | `[cần số liệu: trạng thái phản hồi UART/động cơ khi rút LCD và PASS/FAIL]` |
| **TC11** | Xử lý xung đột nút nhấn và nhấn/giữ tăng giảm tốc trong `MODE_BTN` | Tại `MODE_BTN`, nhấn đồng thời cả hai nút `Run_Forward1` (`PD7`) và `Run_Backward1` (`PD5`); sau đó lần lượt nhấn ngắn và nhấn giữ riêng từng nút `FWD` hoặc `BACK` để tăng/giảm tốc độ. | Khi nhấn đồng thời `FWD + BACK`, hai lệnh triệt tiêu nhau (không thay đổi mục tiêu tốc độ); khi nhấn ngắn hoặc nhấn giữ từng nút, mục tiêu `btn_target` thay đổi theo từng bước `RAMP_STEP_PCT = 2%` mỗi 50 ms và kẹp trong dải `-100%..+100%`. | `[cần số liệu: đáp ứng PWM/log UART khi thao tác nút và PASS/FAIL]` |

---

## 4.3 Khung kết quả đo thực nghiệm

Để đánh giá định lượng đặc tính điều khiển vòng hở của hệ thống sau khi hoàn tất lắp ráp, Bảng 4.3 cung cấp khung ghi nhận quan hệ giữa chu kỳ nhiệm vụ đặt (`duty_pct`), điện áp trung bình cấp cho động cơ, tần số PWM đo được và tốc độ quay đọc từ Encoder trên cả hai chiều thuận (`FWD`) và ngược (`REV`). Tốc độ lý thuyết và tốc độ đo từ thiết bị tham chiếu chuẩn sẽ được điền trực tiếp khi có phép đo.

*Bảng 4.3: Khung kết quả đo đặc tính PWM và tốc độ động cơ theo chu kỳ nhiệm vụ đặt*

| Chế độ / Chiều | `duty_pct` đặt (%) | `OCR` tính toán *(công thức (3.5))* | Điện áp trung bình động cơ (V) | Tần số PWM đo (kHz) | Tốc độ Encoder đo $\text{RPM}_{\text{đo}}$ (RPM) | Tốc độ tham chiếu $\text{RPM}_{\text{chuẩn}}$ (RPM) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `STP` | 0 | 0 | `[cần số liệu: V]` | `[cần số liệu: kHz]` | `[cần số liệu: RPM]` | `[cần số liệu: RPM]` |
| `FWD` | 20 | 51 | `[cần số liệu: V]` | `[cần số liệu: kHz]` | `[cần số liệu: RPM]` | `[cần số liệu: RPM]` |
| `FWD` | 40 | 102 | `[cần số liệu: V]` | `[cần số liệu: kHz]` | `[cần số liệu: RPM]` | `[cần số liệu: RPM]` |
| `FWD` | 60 | 153 | `[cần số liệu: V]` | `[cần số liệu: kHz]` | `[cần số liệu: RPM]` | `[cần số liệu: RPM]` |
| `FWD` | 80 | 204 | `[cần số liệu: V]` | `[cần số liệu: kHz]` | `[cần số liệu: RPM]` | `[cần số liệu: RPM]` |
| `FWD` | 100 | 255 | `[cần số liệu: V]` | `[cần số liệu: kHz]` | `[cần số liệu: RPM]` | `[cần số liệu: RPM]` |
| `REV` | 20 | 51 | `[cần số liệu: V]` | `[cần số liệu: kHz]` | `[cần số liệu: RPM]` | `[cần số liệu: RPM]` |
| `REV` | 40 | 102 | `[cần số liệu: V]` | `[cần số liệu: kHz]` | `[cần số liệu: RPM]` | `[cần số liệu: RPM]` |
| `REV` | 60 | 153 | `[cần số liệu: V]` | `[cần số liệu: kHz]` | `[cần số liệu: RPM]` | `[cần số liệu: RPM]` |
| `REV` | 80 | 204 | `[cần số liệu: V]` | `[cần số liệu: kHz]` | `[cần số liệu: RPM]` | `[cần số liệu: RPM]` |
| `REV` | 100 | 255 | `[cần số liệu: V]` | `[cần số liệu: kHz]` | `[cần số liệu: RPM]` | `[cần số liệu: RPM]` |

Bên cạnh đáp ứng tốc độ, an toàn nhiệt và sai số tốc độ theo tải là hai tiêu chí quan trọng đối với mạch công suất sử dụng ổn áp tuyến tính `LM7805` [5], [6] và IC cầu H tích hợp `DRV8872DDA` (gói `HTSOP-8` có pad tản nhiệt) [2]. Bảng 4.4 thiết lập khung theo dõi dòng tiêu thụ, nhiệt độ vỏ linh kiện sau khi vận hành ổn định (tối thiểu 10 phút) và sai số tương đối giữa tốc độ đo từ Encoder với thiết bị chuẩn theo công thức:

$$\delta = \frac{|\text{RPM}_{\text{đo}} - \text{RPM}_{\text{chuẩn}}|}{\text{RPM}_{\text{chuẩn}}} \times 100\% \tag{4.1}$$

trong đó $\text{RPM}_{\text{đo}}$ là tốc độ đọc từ bộ đếm Encoder trên vi điều khiển và $\text{RPM}_{\text{chuẩn}}$ là tốc độ đo từ thiết bị tham chiếu độc lập (đơn vị RPM).

*Bảng 4.4: Khung kiểm thử dòng tải, nhiệt độ IC và sai số đo tốc độ*

| Điều kiện tải | Mức PWM đặt (%) | Dòng nguồn tổng $I_{\text{load}}$ (A) | Nhiệt độ `LM7805` ($^\circ\text{C}$) | Nhiệt độ `DRV8872DDA` ($^\circ\text{C}$) | Sai số tốc độ $\delta$ (%) | Ghi chú / Hiện tượng bất thường |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Không tải | 50 | `[cần số liệu: A]` | `[cần số liệu: °C]` | `[cần số liệu: °C]` | `[cần số liệu: %]` | `[cần số liệu: ghi chú]` |
| Không tải | 100 | `[cần số liệu: A]` | `[cần số liệu: °C]` | `[cần số liệu: °C]` | `[cần số liệu: %]` | `[cần số liệu: ghi chú]` |
| Mang tải định mức `[cần số liệu: mô-men/điện trở tải]` | 50 | `[cần số liệu: A]` | `[cần số liệu: °C]` | `[cần số liệu: °C]` | `[cần số liệu: %]` | `[cần số liệu: ghi chú]` |
| Mang tải định mức | 100 | `[cần số liệu: A]` | `[cần số liệu: °C]` | `[cần số liệu: °C]` | `[cần số liệu: %]` | `[cần số liệu: ghi chú]` |
| Quá tải ngắn hạn / kẹt trục | `[cần số liệu: %]` | `[cần số liệu: A]` | `[cần số liệu: °C]` | `[cần số liệu: °C]` | `[cần số liệu: %]` | Kiểm tra kích hoạt `OCP`/`~FAULT` [2] |

Khi tiến hành đo đạc thực tế, ba tư liệu hình ảnh gồm ảnh chụp bo mạch đã hàn lắp (Hình 4.2), dạng sóng PWM đo bằng dao động ký tại chân `OC1A`/`OC1B` (Hình 4.3) và ảnh chụp đồng bộ giao diện Serial Terminal với màn hình LCD 16×2 (Hình 4.4) cần được bổ sung vào các khung tương ứng dưới đây để hoàn thiện hồ sơ kiểm chứng phần cứng:

> **[KHUNG CHÈN ẢNH — Hình 4.2]**
>
> *Nội dung cần chụp:* Ảnh chụp bo mạch PCB thực tế mặt trên và mặt dưới sau khi hàn lắp linh kiện, đấu nối nguồn `J4`, động cơ/Encoder `J1`, màn hình LCD `DS1` và mạch nạp/UART. Ghi rõ kích thước tham chiếu cạnh bo mạch và điều kiện chiếu sáng.
>
> *Trạng thái:* Chờ bổ sung ảnh thực tế `[cần số liệu: ảnh mạch PCB đã hàn]`.

*Hình 4.2: Bo mạch PCB thực tế sau khi hàn lắp linh kiện và đấu nối thử nghiệm.*

> **[KHUNG CHÈN ẢNH — Hình 4.3]**
>
> *Nội dung cần chụp:* Ảnh chụp màn hình dao động ký hiển thị dạng sóng PWM tại chân `PB1` (`OC1A`) và `PB2` (`OC1B`) ở các mức chu kỳ nhiệm vụ đại diện (ví dụ 20%, 50%, 80%), có hiển thị rõ tần số đo (mục tiêu 31,25 kHz), biên độ và thời gian tăng/giảm sườn xung.
>
> *Trạng thái:* Chờ bổ sung ảnh thực tế `[cần số liệu: ảnh dao động ký PWM trên OC1A/OC1B]`.

*Hình 4.3: Dạng sóng PWM thực tế tại chân `OC1A` và `OC1B` đo bằng dao động ký.*

> **[KHUNG CHÈN ẢNH — Hình 4.4]**
>
> *Nội dung cần chụp:* Ảnh chụp kết hợp giao diện Serial Terminal (cấu hình 9600 bps, 8N1, thể hiện menu trợ giúp, lệnh điều khiển và dòng telemetry 500 ms) cùng màn hình LCD 16×2 thực tế hiển thị đồng bộ chế độ, chiều quay, phần trăm PWM và tốc độ RPM.
>
> *Trạng thái:* Chờ bổ sung ảnh thực tế `[cần số liệu: ảnh Serial Terminal và LCD 16×2 thực tế]`.

*Hình 4.4: Giao diện Serial Terminal và hiển thị LCD 16×2 trong quá trình vận hành thực tế.*

---

## 4.4 Phân tích sai số định lượng và hạn chế

Ngay cả khi chưa có số liệu đo thực tế, kiến trúc thuật toán và cấu hình phần cứng cố định cho phép tính toán chính xác các nguồn sai số lý thuyết giới hạn dưới của hệ thống.

### 4.4.1 Độ phân giải đo tốc độ bộ mã hóa vòng quay

Trong hàm `motor_rpm_sample()`, số xung kênh A thu được trên ngắt ngoài `INT0` trong cửa sổ thời gian lấy mẫu $T_s$ được quy đổi thành tốc độ quay bằng công thức:

$$\Delta\text{RPM}_{\min} = \frac{60\,000}{\text{PPR} \cdot T_s} \tag{4.2}$$

trong đó $\Delta\text{RPM}_{\min}$ là độ phân giải tốc độ tối thiểu ứng với 1 xung (RPM), $\text{PPR}$ là số xung trên mỗi vòng quay của Encoder (xung/vòng) và $T_s$ là chu kỳ lấy mẫu (ms). Với cấu hình mặc định trong `config.h` (`ENCODER_PPR = 330` xung/vòng và `ENCODER_SAMPLE_MS = 200` ms):

$$\Delta\text{RPM}_{\min} = \frac{60\,000}{330 \times 200} = \frac{60\,000}{66\,000} \approx 0,91\text{ RPM}$$

Kết quả này cho thấy sai số lượng tử do đếm xung rời rạc là khoảng ±1 xung, tương đương ±0,91 RPM. Ngoài ra, phép chia số nguyên `int32_t` trong `motor_rpm_sample()` cắt phần thập phân về phía 0, làm phát sinh thêm sai số làm tròn nhỏ hơn 1 RPM. Về mặt động học, phương pháp đếm xung theo cửa sổ cố định tạo ra độ trễ phản ứng tối đa bằng một chu kỳ lấy mẫu 200 ms. Mặt khác, biến đếm `enc_ticks` kiểu `int16_t` (tối đa 32 767 xung/chu kỳ) tương ứng dải đo lý thuyết gần 29 788 RPM với $\text{PPR} = 330$, không gây nguy cơ tràn biến đối với các động cơ DC chổi than thông thường.

### 4.4.2 Sai số tốc độ baud của giao tiếp UART

Theo tài liệu kỹ thuật ATmega8/ATmega8L [1], ở chế độ không đồng bộ thông thường (`U2X = 0`), giá trị bộ chia baud được xác định theo:

$$\text{UBRR}_{\text{lt}} = \frac{f_{\text{CPU}}}{16 \cdot \text{BAUD}} - 1 \tag{4.3}$$

Với $f_{\text{CPU}} = 8\,000\,000\text{ Hz}$ và tốc độ mục tiêu $\text{BAUD} = 9600\text{ bps}$, giá trị tính toán là $\text{UBRR}_{\text{lt}} = 51,08$. Firmware `uart_cli.cpp` chọn số nguyên `UBRRL = 51` (`UBRRH = 0`), dẫn đến tốc độ baud thực tế:

$$\text{BAUD}_{\text{thực}} = \frac{8\,000\,000}{16 \times (51 + 1)} \approx 9615,38\text{ bps}$$

Sai số tương đối so với tốc độ chuẩn 9600 bps là:

$$\varepsilon_{\text{baud}} = \frac{9615,38 - 9600}{9600} \times 100\% \approx +0,16\%$$

Sai số $+0,16\%$ này rất nhỏ so với biên sai số tổng cộng thường chấp nhận được của khung truyền UART bất đồng bộ 10 bit (1 start, 8 data, 1 stop). Trong vận hành thực tế, sai số tổng còn cộng thêm độ trôi tần số của thạch anh `Y1` ($8\text{ MHz}$) theo nhiệt độ môi trường `[cần xác minh: dung sai ppm của thạch anh Y1 lắp trên mạch]`.

### 4.4.3 Độ phân giải lượng tử hóa PWM 8-bit

Timer1 được cấu hình ở chế độ Fast PWM 8-bit (`WGM12:0 = 5`, hệ số chia tần 1) cho tần số sóng mang 31,25 kHz và giá trị thanh ghi so sánh `OCR1A`/`OCR1B` nguyên từ `0` đến `255`. Trong `motor_drive()`, phép chuyển đổi `ocr = (uint16_t)duty * 255 / 100` tạo ra bước lượng tử hóa nhỏ nhất:

$$\Delta D_{\min} = \frac{1}{255} \times 100\% \approx 0,39\%$$

Do biến đầu vào `duty` chỉ nhận các số nguyên từ `0` đến `100` (bước 1%) và phép chia nguyên cắt bỏ phần thập phân, mức chu kỳ nhiệm vụ thực tế có thể lệch nhẹ so với giá trị đặt tối đa dưới 0,39% (ví dụ: `duty = 50%` nạp `OCR = 127`, tương đương $127/255 \approx 49,80\%$). Ở tần số thấp hoặc dải tốc độ nhỏ, ma sát tĩnh của động cơ thường chi phối nhiều hơn sai lệch 0,39% này.

### 4.4.4 Các hạn chế kỹ thuật và lưu ý vận hành

Từ thiết kế phần cứng, mã nguồn firmware và phạm vi hiện tại của đồ án, hệ thống tồn tại sáu hạn chế cần ghi nhận rõ:

- **Điều khiển vòng hở:** Firmware điều chỉnh `duty_pct` theo biến trở hoặc lệnh nút nhấn/UART và chỉ dùng Encoder để giám sát tốc độ; chưa triển khai bộ điều khiển vòng kín PI/PID để tự động bù sụt tốc khi tải thay đổi hoặc khi điện áp nguồn dao động.
- **Tham số `ENCODER_PPR` cố định trong mã nguồn:** Giá trị mặc định `330` xung/vòng phải chỉnh tay và biên dịch lại theo đúng thông số động cơ thực tế; nếu chọn sai sẽ gây sai lệch tỷ lệ tuyến tính toàn dải tốc độ đo.
- **Chưa khai thác giải mã Encoder 4× quadrature:** Dù `config.h` ghi chú chân `PD3` gắn nhãn `INT1`, `motor_control.cpp` hiện chỉ bật ngắt cạnh lên `INT0` (`PD2`) và đọc mức logic `PD3` để phân chiều. So với giải mã cả hai cạnh của hai kênh (4×), độ phân giải góc hiện tại thấp hơn bốn lần, hạn chế độ mịn khi đo tốc độ rất chậm.
- **Tổn hao nhiệt tuyến tính trên `LM7805`:** Mạch cấp nguồn logic dùng ổn áp tuyến tính với công suất tiêu tán $P_d \approx (V_{in} - 5) \cdot I_{\text{load}}$ [5], [6]. Nếu cấp nguồn động cơ $V_{in}$ cao (ví dụ 24 V đến 35 V) mà không có tản nhiệt phù hợp cho gói `TO-220`, IC `LM7805` sẽ phát nhiệt lớn và có thể kích hoạt ngắt quá nhiệt nội tại. Ngoài ra, cần lưu ý điều kiện $V_M$ tối thiểu cho `DRV8872DDA` ($6,5\text{ V}$) [2]: nếu chỉ cấp nguồn logic hoặc chưa cấp nguồn động cơ khi thử nghiệm, mạch khóa sụt áp `UVLO` sẽ giữ chân `~FAULT` ở mức thấp và khóa cầu H.
- **Chưa có chức năng đo dòng tải định lượng:** Hệ thống chỉ dựa vào cơ chế bảo vệ quá dòng (`OCP`) nội tại và báo lỗi nhị phân qua chân `~FAULT` của `DRV8872DDA` [2], chưa đọc giá trị dòng tức thời về ADC để hiển thị hoặc cảnh báo sớm trên LCD/UART.
- **Thiếu dữ liệu thực nghiệm và một số xác minh linh kiện:** Các bảng đo Bảng 4.2–4.4 chưa có kết quả đo thực tế trên bo mạch đã hàn; kết quả kiểm tra ERC/DRC KiCad, giá trị chính xác các ngưỡng `V_UVLO`, `I_OCP`, `T_SD` trong bản PDF đầy đủ datasheet `SLVSCZ0C` của `DRV8872DDA` và hãng sản xuất thực tế của `SS34` (gói `SMA`) / `SS8050` vẫn cần xác minh thêm trước khi triển khai sản xuất lặp lại [2], [9], [10], [11].

---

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
