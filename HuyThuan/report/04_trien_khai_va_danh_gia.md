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
