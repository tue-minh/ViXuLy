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
