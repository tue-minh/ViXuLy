# Kiến trúc báo cáo và Bảng quy ước dùng chung (Shared Registry)

> **Vai trò tài liệu:** Đây là **nguồn chân lý duy nhất (Single Source of Truth)** cho toàn bộ quá trình biên soạn, rà soát và dàn trang báo cáo đồ án. Mọi tác nhân `academic-writer`, `academic-researcher`, `academic-reviewer` và script sinh tài liệu (`tools/generate_figures.py`, `tools/md_to_docx.py`, `tools/verify_docx.py`) phải tuân thủ nghiêm ngặt cấu trúc, ký hiệu, thuật ngữ và thông số trong tài liệu này.
>
> **Nguyên tắc bảo toàn dữ liệu:** Không tự đặt số liệu đo thực nghiệm, giá trị linh kiện chưa xác nhận hoặc trích dẫn chưa kiểm chứng. Mọi mục chưa có dữ liệu phải gắn thẻ chuẩn `[cần số liệu: ...]`, `[cần xác minh]` hoặc `[cần nguồn: ...]`.

---

## 1. Thông tin định danh đề tài và Quy cách trình bày

| Thuộc tính | Quy định thống nhất |
|---|---|
| **Tên đề tài** | Thiết kế hệ thống điều khiển và giám sát tốc độ động cơ DC sử dụng vi điều khiển ATmega8L-8P và IC cầu H DRV8872DDA |
| **Loại văn bản** | Báo cáo Đồ án môn học / Báo cáo kỹ thuật đầy đủ (kết hợp khung *Báo cáo Đồ án* và *Báo cáo kỹ thuật*) |
| **Cấu trúc tổng thể** | Phần đầu + 5 chương nội dung chính + Tài liệu tham khảo + 2 Phụ lục (Phụ lục A, Phụ lục B) |
| **Dung lượng mục tiêu** | Khoảng **25–35 trang Word** (tính toàn văn bản sau khi dàn trang và chèn đủ hình ảnh/bảng biểu) |
| **Khổ giấy & Căn lề** | A4 (210 mm × 297 mm); Lề trái **3,0 cm**, trên **2,0 cm**, phải **2,0 cm**, dưới **2,0 cm** |
| **Phông chữ & Cỡ chữ** | **Times New Roman**, **13 pt** cho nội dung chính; giãn dòng **1,35** |
| **Chuẩn trích dẫn** | **IEEE** duy nhất toàn báo cáo (`[1]`, `[2], [3]`, `[1]–[4]`, đánh số theo thứ tự xuất hiện) |
| **Định dạng số & đơn vị** | Chuẩn SI; có khoảng trắng giữa số và đơn vị (`5 V`, `8 MHz`, `31,25 kHz`, `200 ms`); dùng **dấu phẩy thập phân** (`3,14`, `53,0%`, `85,00 mm`) trong văn bản tiếng Việt; giữ nguyên **dấu chấm thập phân** trong mã nguồn, lệnh và file cấu hình |
| **Độ sâu đề mục** | Tối đa **3 cấp** (`1`, `1.1`, `1.1.1`) |
| **Thông tin trang bìa (placeholder)** | `[TÊN TRƯỜNG]`, `[TÊN KHOA]`, `[TÊN MÔN HỌC]`, `[Họ và tên sinh viên / MSSV]`, `[Giảng viên hướng dẫn]`, `[Tháng/Năm]` |

---

## 2. Dàn ý chi tiết 5 chương (Blueprint)

> **Lưu ý cấu trúc:** Các phần đầu (Trang bìa, Lời cảm ơn, Tóm tắt, Mục lục, Danh mục hình vẽ, Danh mục bảng biểu, Danh mục từ viết tắt và ký hiệu) chiếm khoảng **4–5 trang**. Năm chương chính chiếm khoảng **21–26 trang**. Tài liệu tham khảo và Phụ lục A–B chiếm khoảng **4–5 trang**. Tổng dự kiến **29–35 trang Word**.

### Phần đầu (≈ 4–5 trang) — Ghép ở bước lắp ráp `BAO_CAO_TONG_HOP.md`
- Trang bìa (sử dụng các placeholder quy định ở Mục 1).
- Lời cảm ơn (ngắn gọn, súc tích, không sáo rỗng).
- Tóm tắt báo cáo (≈ 200–300 từ: bối cảnh ngắn gọn, mục tiêu, phương pháp thiết kế phần cứng/phần mềm, kết quả kiểm chứng biên dịch và giới hạn hiện tại chưa có đo thực tế).
- Mục lục tự động (hoặc khung mục lục cho Word cập nhật).
- Danh mục hình vẽ, Danh mục bảng biểu, Danh mục từ viết tắt và ký hiệu.

---

### Chương 1: Mở đầu (≈ 2–3 trang) — File: `report/01_mo_dau.md`
*(Viết sau khi hoàn thành Chương 2–5 để đảm bảo khớp tuyệt đối số liệu và kết luận.)*

- **1.1 Đặt vấn đề** (≈ 0,6 trang)
  - *Mục tiêu mục:* Xác định bài toán thực tiễn cần giải quyết (điều khiển chiều quay, tốc độ động cơ DC, giám sát tốc độ và bảo vệ phần cứng trong một bo mạch gọn nhẹ).
  - *Luận điểm (Claim → Evidence → Analysis):* Động cơ DC chổi than cần tầng công suất cầu H tích hợp bảo vệ kết hợp vi điều khiển 8-bit có ngoại vi PWM, ngắt ngoài và giao tiếp nối tiếp → ATmega8L-8P cùng DRV8872DDA đáp ứng đủ ngoại vi trong gói tài nguyên giới hạn (7680 B Flash ứng dụng, 1024 B RAM) → Đề tài hướng tới một thiết kế mạch in 2 lớp hoàn chỉnh kèm firmware không chặn (non-blocking), có thể kiểm chứng từng khâu và mở rộng.
  - *Nguồn/bằng chứng cần:* `[cần nguồn: tài liệu ứng dụng điều khiển động cơ DC cơ bản / datasheet tổng quan]`.
- **1.2 Mục tiêu đề tài** (≈ 0,5 trang)
  - *Mục tiêu mục:* Định nghĩa rõ 1 mục tiêu tổng quát và 5 mục tiêu cụ thể có mã `MT1`–`MT5` (liên kết trực tiếp với Ma trận ở Mục 3).
  - *Nội dung:* `MT1` (Thiết kế phần cứng PCB 2 lớp KiCad), `MT2` (Điều khiển PWM + đảo chiều + tăng/giảm tốc mượt + 2 chế độ), `MT3` (Đo tốc độ Encoder qua ngắt ngoài và xử lý lọc số EMA cho biến trở), `MT4` (Giám sát đa kênh LCD I2C + UART CLI và bảo vệ lỗi phần cứng `~FAULT`), `MT5` (Biên dịch tối ưu trên ATmega8, không cảnh báo, xây dựng kịch bản kiểm thử).
- **1.3 Đối tượng và phạm vi nghiên cứu** (≈ 0,5 trang)
  - *Mục tiêu mục:* Khoanh vùng rõ những gì đề tài **thực hiện** và **chưa thực hiện** (động cơ DC chổi than, điều khiển vòng hở có giám sát tốc độ Encoder — **không** triển khai bộ điều khiển vòng kín PID ở phiên bản hiện tại; số liệu đo thực nghiệm chưa có, báo cáo trình bày khung đánh giá và chờ bổ sung đo đạc).
  - *Luận điểm:* Việc nêu rõ giới hạn giúp đảm bảo tính trung thực khoa học và định hướng rõ cho Chương 5.
- **1.4 Phương pháp thực hiện** (≈ 0,4 trang)
  - *Mục tiêu mục:* Trình bày ngắn gọn quy trình kỹ thuật: khảo sát tài liệu kỹ thuật/datasheet → thiết kế sơ đồ nguyên lý và PCB trên KiCad (xuất Gerber) → lập trình firmware theo mô-đun C/C++ trên PlatformIO/MiniCore → kiểm tra biên dịch, phân tích mã nguồn tĩnh và xây dựng quy trình kiểm thử thực tế.
- **1.5 Bố cục báo cáo** (≈ 0,3 trang)
  - *Mục tiêu mục:* Giới thiệu ngắn gọn nội dung từ Chương 1 đến Chương 5 và Phụ lục A–B.

---

### Chương 2: Tổng quan và cơ sở lý thuyết (≈ 6–8 trang) — File: `report/02_co_so_ly_thuyet.md`

- **2.1 Tổng quan phương pháp điều khiển tốc độ động cơ DC** (≈ 1,2 trang)
  - *Mục tiêu mục:* Giải thích nguyên lý điều chỉnh điện áp phần ứng trung bình bằng PWM và đảo chiều bằng mạch cầu H.
  - *Luận điểm:* Điều chế độ rộng xung (PWM) giảm tổn hao công suất trên phần tử chuyển mạch so với điều khiển tuyến tính → Hệ thức điện áp trung bình theo chu kỳ nhiệm vụ và yêu cầu tần số trên ngưỡng nghe được → Lựa chọn tần số 31,25 kHz từ Timer1 8-bit tránh tiếng rít âm thanh ở động cơ.
  - *Công thức dự kiến:* `(2.1)` Điện áp trung bình $U_{\text{tb}} = D \cdot U_{\text{nguồn}}$; `(2.2)` Tần số Fast PWM 8-bit $f_{\text{PWM}} = \frac{f_{\text{CPU}}}{N \cdot 256}$.
  - *Hình/Bảng:* `Hình 2.2` *(placeholder: dạng sóng PWM và xung pha A/B từ Encoder)*.
  - *Nguồn cần:* `[cần nguồn: giáo trình/sách truyền động điện hoặc ứng dụng PWM điều khiển động cơ DC]`.
- **2.2 Vi điều khiển ATmega8L-8P** (≈ 1,5 trang)
  - *Mục tiêu mục:* Trình bày kiến trúc lõi AVR 8-bit, giới hạn bộ nhớ, cấu hình xung nhịp 8 MHz và các ngoại vi liên quan trực tiếp đến hệ thống.
  - *Luận điểm:* ATmega8L-8P (kiểu chân DIP-28) tích hợp sẵn Timer1 (kênh `OC1A`/`OC1B`), ngắt ngoài `INT0`, bộ chuyển đổi ADC 10-bit, giao diện TWI (I2C) và USART phần cứng → Đáp ứng đồng bộ cả điều khiển và giám sát mà không cần IC giao tiếp mở rộng trừ PCF8574T cho LCD → Yêu cầu quản lý chặt SRAM (1024 B) và Flash (7680 B sau bootloader MiniCore), lý giải quyết định dùng số nguyên dấu/không dấu và tránh `String`/`float`/`double`.
  - *Hình/Bảng:* `Hình 2.1` *(placeholder: sơ đồ khối ngoại vi liên quan ATmega8L-8P và DRV8872DDA)*.
  - *Nguồn cần:* `[cần nguồn: Datasheet chính thức Microchip/Atmel ATmega8/ATmega8L]`.
- **2.3 IC điều khiển cầu H DRV8872DDA** (≈ 1,5 trang)
  - *Mục tiêu mục:* Phân tích nguyên lý bảng chân lý điều khiển `IN1`/`IN2` (Forward, Reverse, Brake, Coast), cảm biến dòng/bảo vệ nội tại và chân báo lỗi hở máng (`~FAULT`).
  - *Luận điểm:* Sử dụng IC tích hợp như DRV8872DDA đơn giản hóa bố trí mạch so với cầu H rời BJT/MOSFET và bổ sung bảo vệ `UVLO`, `OCP`, `TSD` → Phân tích ý nghĩa của tín hiệu `~FAULT` mức tích cực thấp (active-LOW) và yêu cầu điện trở kéo lên ngoài → Phân tích ngắn gọn tiêu chí lựa chọn thông qua bảng so sánh với các IC cùng phân khúc.
  - *Bảng dự kiến:* `Bảng 2.1` (So sánh IC cầu H `DRV8872DDA` với các phương án đối chứng `[cần nguồn: datasheet từng IC]`); `Bảng 2.2` (Tổng hợp cơ chế bảo vệ phần cứng của DRV8872DDA `[cần nguồn: datasheet TI DRV8872]`).
  - *Nguồn cần:* `[cần nguồn: Datasheet chính thức Texas Instruments DRV8872]`.
- **2.4 Nguyên lý đo tốc độ bằng bộ mã hóa vòng quay (Encoder) và lọc số EMA** (≈ 1,2 trang)
  - *Mục tiêu mục:* Cơ sở toán học xác định tốc độ vòng/phút (RPM) từ xung ngắt đơn cạnh lên kênh A kết hợp mức logic kênh B, và nguyên lý lọc trung bình trượt hàm mũ (EMA) bằng dịch bit cho giá trị ADC biến trở.
  - *Luận điểm:* Đo đếm xung trong cửa sổ thời gian cố định $T_s = 200\text{ ms}$ giúp cân bằng độ phân giải RPM và độ trễ cập nhật; dùng dịch bit `POT_SMOOTH_SHIFT = 2` ($\alpha = 1/4$) cho EMA hoàn toàn bằng số nguyên giúp triệt tiêu nhiễu ADC mà không tốn tài nguyên dấu phẩy động.
  - *Công thức dự kiến:* `(2.3)` Công thức tính RPM: $\text{RPM} = \frac{N_{\text{xung}} \cdot 60\,000}{\text{PPR} \cdot T_s}$; `(2.4)` Công thức EMA số nguyên tương đương $y[k] = y[k-1] + \frac{x[k] - y[k-1]}{2^s}$.
  - *Nguồn cần:* `[cần nguồn: tài liệu kỹ thuật cảm biến Encoder quang/từ và lý thuyết lọc EMA số nguyên]`.
- **2.5 Cơ sở giao tiếp TWI (I2C) với LCD 16×2 và giao tiếp nối tiếp UART** (≈ 1,0 trang)
  - *Mục tiêu mục:* Giải thích giao thức TWI/I2C ở mức thanh ghi điều khiển chip mở rộng PCF8574T (điều khiển LCD HD44780 chế độ 4-bit) và giao tiếp UART bất đồng bộ (9600 bps, khung 8N1) phục vụ giao diện dòng lệnh CLI.
  - *Luận điểm:* Viết trình điều khiển TWI mức thanh ghi trực tiếp thay vì thư viện `<Wire.h>` giúp tiết kiệm RAM/Flash và bổ sung cơ chế thoát chờ khi lỗi bus (`TWI_TIMEOUT_LOOPS = 2000`), tránh treo vòng lặp chính.
  - *Công thức dự kiến:* `(2.5)` Công thức tốc độ bit TWI $f_{\text{SCL}} = \frac{f_{\text{CPU}}}{16 + 2 \cdot \text{TWBR} \cdot 4^{\text{TWPS}}}$; `(2.6)` Công thức bộ chia Baud UART ($\text{U2X} = 0$): $\text{UBRR} = \frac{f_{\text{CPU}}}{16 \cdot \text{BAUD}} - 1$.
  - *Nguồn cần:* `[cần nguồn: Datasheet NXP PCF8574/PCF8574T, Hitachi HD44780U, Datasheet ATmega8 mục TWI & USART]`.

---

### Chương 3: Phân tích và thiết kế hệ thống (≈ 8–10 trang) — File: `report/03_thiet_ke_he_thong.md`

- **3.1 Yêu cầu kỹ thuật và kiến trúc tổng thể hệ thống** (≈ 1,3 trang)
  - *Mục tiêu mục:* Chuyển hóa `MT1`–`MT5` thành đặc tả chức năng và phi chức năng; trình bày sơ đồ khối liên kết giữa khối nguồn, khối vi điều khiển, khối công suất DRV8872DDA, khối cảm biến/ngõ vào (Encoder, biến trở, 3 nút nhấn) và khối hiển thị/giao tiếp (LCD I2C, UART).
  - *Luận điểm:* Kiến trúc phân khối rõ ràng cô lập tín hiệu logic với đường công suất động cơ, đồng thời cho phép mở rộng/thay thế độc lập từng mô-đun phần mềm.
  - *Hình dự kiến:* **`Hình 3.1`: Sơ đồ khối tổng thể hệ thống (`figures/fig_01_system_block.png`)** — *sinh tự động*.
- **3.2 Thiết kế phần cứng** (≈ 3,0 trang)
  - **3.2.1 Phân bổ chân kết nối vi điều khiển ATmega8L-8P**
    - *Mục tiêu:* Lập ánh xạ chính xác chân `PD2`–`PD7`, `PB1`–`PB2`, `PC0`, `PC4`–`PC5` (TWI), `PD0`–`PD1` (UART), và các chân giao tiếp ISP/nguồn `[cần xác minh chi tiết netlist từ KiCad]`.
    - *Bảng dự kiến:* **`Bảng 3.1`: Bảng phân công chân kết nối trên ATmega8L-8P (DIP-28)**.
  - **3.2.2 Sơ đồ nguyên lý các khối chức năng**
    - *Mục tiêu:* Phân tích thiết kế khối nguồn `[cần số liệu: điện áp cấp nguồn động cơ, dòng tối đa, IC ổn áp 5 V]`, khối vi điều khiển + nạp ISP, khối công suất DRV8872DDA (kèm kéo lên `~FAULT`, tụ bypass `[cần xác minh giá trị linh kiện từ schematic]`), khối nút nhấn (active-HIGH, không bật pull-up nội), khối biến trở, khối Encoder (kéo lên ngoài), và khối LCD I2C PCF8574T (`0x20`).
    - *Hình dự kiến:* **`Hình 3.2`: Sơ đồ nguyên lý mạch tổng thể thiết kế trên KiCad** — *(placeholder: khung chèn ảnh xuất từ `hardware/hardware.kicad_sch`)*.
  - **3.2.3 Thiết kế mạch in PCB 2 lớp**
    - *Mục tiêu:* Trình bày thông số đã kiểm chứng của `hardware/hardware.kicad_pcb`: 2 lớp đồng (`F.Cu`, `B.Cu`), kích thước **85,00 mm × 85,68 mm**, **44 footprints**, **415 tracks**, **64 vias**, gói xuất sản xuất Gerber `hardware/HuyThuan_Gerber/HuyThuan.zip`. Phân tích nguyên tắc bố trí tách vùng công suất/logic, độ rộng đường mạch `[cần số liệu: độ rộng trace công suất/tín hiệu]`, phủ đồng GND và kiểm tra DRC `[cần số liệu: kết quả chạy DRC/ERC KiCad]`.
    - *Hình dự kiến:*
      - **`Hình 3.3`: Bản vẽ bố trí mạch in PCB 2 lớp (`F.Cu`, `B.Cu`)** — *(placeholder: khung chèn ảnh KiCad PCB 2D)*.
      - **`Hình 3.4`: Mô hình 3D bo mạch PCB hoàn thiện** — *(placeholder: khung chèn ảnh KiCad 3D Viewer)*.
- **3.3 Thiết kế phần mềm (Firmware)** (≈ 4,2 trang)
  - **3.3.1 Kiến trúc mô-đun và quy chuẩn lập trình tối ưu cho ATmega8**
    - *Mục tiêu:* Trình bày cách tổ chức 5 mô-đun trong `firmware/include/` và `firmware/src/`: `config.h`, `motor_control`, `buttons`, `lcd_i2c`, `uart_cli`, `main.cpp`. Giải thích các ràng buộc kỹ thuật bắt buộc: không dùng `String`, `float`, `double`, `<Wire.h>`; chuỗi hằng đặt trong bộ nhớ Flash (`PROGMEM`/`PSTR`).
    - *Bảng dự kiến:* **`Bảng 3.2`: Bảng thông số cấu hình thời gian, tinh chỉnh và hằng số firmware (`config.h`)**.
  - **3.3.2 Thiết kế vòng lặp điều khiển không chặn và thuật toán tăng/giảm tốc (Ramp)**
    - *Mục tiêu:* Phân tích cơ chế định thời đa tác vụ dựa trên `millis()` với 4 chu kỳ độc lập (`RAMP_INTERVAL_MS = 50 ms`, `ENCODER_SAMPLE_MS = 200 ms`, `LCD_REFRESH_MS = 200 ms`, `UART_LOG_INTERVAL_MS = 500 ms`), cơ chế giới hạn tốc độ thay đổi `RAMP_STEP_PCT = 2% / 50 ms` (từ 0% đến 100% trong 2,5 s) và chống dội nút nhấn (`BTN_DEBOUNCE_MS = 30 ms`, giữ dừng đổi chế độ `BTN_STOP_HOLD_MS = 1500 ms`).
    - *Hình dự kiến:* **`Hình 3.5`: Lưu đồ thuật toán vòng lặp không chặn (`loop()`)** — *sinh tự động (`figures/fig_02_firmware_flow.png`)*.
  - **3.3.3 Máy trạng thái chế độ hoạt động và xử lý bảo vệ `~FAULT`**
    - *Mục tiêu:* Phân tích chuyển đổi trạng thái giữa `MODE_POT`, `MODE_BTN` và chốt lỗi `FAULT`; cơ chế bảo toàn giá trị `out` khi chuyển chế độ (bumpless transfer); xử lý lệnh xung đột (nhấn đồng thời `FWD` và `BACK` hủy nhau; lệnh `V <n>` tự chuyển sang `MODE_BTN`; chế độ `MODE_POT` khóa chiều theo `pot_dir`, khởi động ở `DIR_STOP`); cơ chế cắt công suất tức thì khi `~FAULT` tích cực thấp và chỉ xóa lỗi bằng lệnh `C` hoặc nhấn `STOP` khi chân `~FAULT` đã trở về mức cao.
    - *Hình dự kiến:* **`Hình 3.6`: Sơ đồ máy trạng thái chế độ hoạt động và bảo vệ lỗi** — *sinh tự động (`figures/fig_03_mode_state_machine.png`)*.
    - *Bảng dự kiến:* **`Bảng 3.4`: Ánh xạ chức năng các chế độ hoạt động và quy tắc xử lý xung đột lệnh**.
  - **3.3.4 Thiết kế ngoại vi PWM, ngắt Encoder, ADC/EMA và giao diện LCD/UART**
    - *Mục tiêu:* Mô tả chi tiết cấu hình Timer1 Fast PWM 8-bit (`31,25 kHz`, chế độ coast khi duty 0%), cơ chế đọc nguyên tử `enc_ticks` trong `motor_rpm_sample()` (`cli()` / khôi phục `SREG`), lưu ý kỹ thuật về việc chỉ dùng ngắt cạnh lên `INT0` (`PD2`) và đọc mức `PD3` (chưa dùng `INT1`), đọc ADC0 với vùng chết `POT_DEADBAND_PCT = 2%`, cơ chế cache khung hình 2×16 ký tự giảm lưu lượng I2C trên LCD và tập lệnh UART CLI (`F`, `B`, `S`, `M`, `V <n>`, `L`, `C`, `H`/`?`).
    - *Bảng dự kiến:* **`Bảng 3.3`: Định dạng bản tin LCD 16×2 qua PCF8574T và tập lệnh giao diện UART CLI**.
    - *Công thức dự kiến:* `(3.1)` Chuyển đổi phần trăm duty sang thanh ghi so sánh `OCR1A`/`OCR1B`: $\text{OCR} = \lfloor \frac{D_{\%} \cdot 255}{100} \rfloor$; `(3.2)` Thời gian tăng tốc danh định $t_{\text{ramp}} = \frac{100}{\Delta D} \cdot T_{\text{ramp}} = 2,5\text{ s}$.

---

### Chương 4: Triển khai, kiểm thử và đánh giá kết quả (≈ 4–6 trang) — File: `report/04_trien_khai_va_danh_gia.md`

> **Nguyên tắc bắt buộc cho Chương 4:** Hiện **chưa có** số liệu đo thực tế và ảnh bo mạch/dao động ký. Phải tách bạch tuyệt đối: (a) **kết quả đã kiểm chứng** (môi trường biên dịch, Flash/RAM, 0 cảnh báo, quét token cấm, gói Gerber) và (b) **kịch bản/khung chờ bổ sung đo thực nghiệm** (gắn rõ thẻ `[cần số liệu: ...]` và khung placeholder ảnh).

- **4.1 Môi trường triển khai và quy trình nạp firmware** (≈ 0,8 trang)
  - *Mục tiêu mục:* Trình bày cấu hình PlatformIO/MiniCore (`platformio.ini`: ATmega8, `8 MHz`, `avrdude`, giao thức `stk500v1`, tốc độ `19200 bps`, cổng `COM15`), quy trình biên dịch và gói file Gerber sẵn sàng đặt mạch (`HuyThuan.zip`).
  - *Hình dự kiến:* **`Hình 4.2`: Ảnh chụp bo mạch thực tế sau khi hàn lắp và đấu nối động cơ** — *(placeholder: khung chèn ảnh thực tế)*.
- **4.2 Kết quả biên dịch và phân tích tài nguyên bộ nhớ** (≈ 1,2 trang)
  - *Mục tiêu mục:* Đánh giá mức sử dụng tài nguyên đã kiểm chứng trên ATmega8: **Flash 4068 / 7680 B (53,0%)**, **RAM 156 / 1024 B (15,2%)**, **0 cảnh báo**, thoát lệnh biên dịch mã `0`; kết quả quét mã nguồn cấm (`String`, `float`, `double`, `<Wire.h>`) rỗng.
  - *Luận điểm:* Dư địa Flash 47,0% (3612 B) và RAM 84,8% (868 B) chứng minh chiến lược viết trình điều khiển thanh ghi trực tiếp và dùng số nguyên hiệu quả, đủ không gian để bổ sung vòng kín PID hoặc giao thức nâng cao mà không tràn bộ nhớ.
  - *Hình dự kiến:* **`Hình 4.1`: Biểu đồ phân bổ tài nguyên bộ nhớ Flash và RAM trên ATmega8 (`figures/fig_04_memory_usage.png`)** — *sinh tự động*.
  - *Bảng dự kiến:* **`Bảng 4.1`: Kết quả biên dịch firmware và sử dụng tài nguyên bộ nhớ**; **`Bảng 4.2`: Kết quả quét kiểm tra an toàn mã nguồn và cảnh báo biên dịch**.
- **4.3 Kịch bản kiểm thử phần cứng và phần mềm (chờ đo thực nghiệm)** (≈ 1,5 trang)
  - *Mục tiêu mục:* Thiết lập các trường hợp kiểm thử (TC01–TC10) có tiêu chí đạt rõ ràng: cấp nguồn & kiểm tra `UVLO`, dạng sóng PWM `31,25 kHz`, đảo chiều `FWD`/`BACK` + ramp 2,5 s, chuyển đổi chế độ `MODE_POT`/`MODE_BTN` bảo toàn tốc độ, nhấn giữ `STOP` ≥ 1,5 s, chống xung đột nút nhấn, hiển thị LCD `0x20`, lệnh UART CLI 9600 bps, đo Encoder & cực tính `ENCODER_INVERT_DIR`, giả lập lỗi `~FAULT` và xóa lỗi.
  - *Bảng dự kiến:* **`Bảng 4.3`: Kịch bản và kết quả kiểm thử chức năng phần cứng – phần mềm** *(cột kết quả đo thực tế ghi `[cần số liệu: ...]`)*.
  - *Hình dự kiến:* **`Hình 4.3`: Dạng sóng PWM thực tế tại chân `OC1A`/`OC1B` đo bằng dao động ký** — *(placeholder: khung chèn ảnh dao động ký)*.
- **4.4 Khung đánh giá đặc tính vận hành và sai số (chờ đo thực nghiệm)** (≈ 1,0 trang)
  - *Mục tiêu mục:* Thiết lập bảng đo quan hệ giữa `duty_pct` đặt (0%, 20%, 40%, 60%, 80%, 100%, cả hai chiều `FWD`/`REV`) và tốc độ đo được qua Encoder so với đồng hồ đo tốc độ tham chiếu; nêu các nguồn sai số tiềm ẩn (độ phân giải cửa sổ mẫu 200 ms, thông số `ENCODER_PPR` mặc định 330 xung/vòng cần hiệu chỉnh theo động cơ thực, sai số làm tròn phép chia nguyên, trễ cơ học, nhiễu nguồn/tiếp xúc).
  - *Công thức dự kiến:* `(4.1)` Độ phân giải đo RPM tối thiểu $\Delta\text{RPM}_{\min} = \frac{60\,000}{\text{PPR} \cdot T_s}$; `(4.2)` Sai số tương đối tốc độ $\delta = \frac{|\text{RPM}_{\text{đo}} - \text{RPM}_{\text{chuẩn}}|}{\text{RPM}_{\text{chuẩn}}} \times 100\%$.
  - *Bảng dự kiến:* **`Bảng 4.4`: So sánh tốc độ đặt (duty cycle PWM) và tốc độ đo thực tế qua Encoder** *(ghi `[cần số liệu: ...]` cho mọi ô đo)*.
  - *Hình dự kiến:* **`Hình 4.4`: Đáp ứng tốc độ vận hành động cơ và hiển thị trên LCD 16×2 / UART** — *(placeholder: khung chèn ảnh / đồ thị thực nghiệm)*.
- **4.5 Thảo luận ưu điểm, hạn chế và các rủi ro cần lưu ý khi vận hành** (≈ 0,8 trang)
  - *Mục tiêu mục:* Tổng hợp điểm mạnh kiến trúc (tối ưu bộ nhớ, non-blocking, bảo vệ phần cứng + phần mềm), các giới hạn hiện tại (chưa đo thực tế, điều khiển vòng hở chưa bù tải, `ENCODER_PPR` đang là hằng số cấu hình 330, chỉ đếm 1 cạnh kênh A thay vì 4× quadrature), và lưu ý kỹ thuật quan trọng khi cấp nguồn thử nghiệm (bẫy `UVLO` của DRV8872 khi chưa cấp nguồn động cơ, kiểm tra `ENCODER_INVERT_DIR`).

---

### Chương 5: Kết luận và hướng phát triển (≈ 1,5–2 trang) — File: `report/05_ket_luan.md`

- **5.1 Kết luận** (≈ 1,0 trang)
  - *Mục tiêu mục:* Đối chiếu và trả lời trực tiếp từng mục tiêu `MT1`–`MT5` từ Chương 1 dựa trên bằng chứng ở Chương 3 và Chương 4. Tuyệt đối **không đưa thêm dữ kiện mới**. Phân định rành mạch phần **đã hoàn thành/kiểm chứng** (thiết kế PCB/Gerber, kiến trúc firmware mô-đun, biên dịch sạch 53,0% Flash / 15,2% RAM, 0 cảnh báo) và phần **đang chờ xác nhận thực nghiệm** (hàn mạch, đo dao động ký, hiệu chỉnh `ENCODER_PPR`, kiểm thử tải).
- **5.2 Hướng phát triển** (≈ 0,6 trang)
  - *Mục tiêu mục:* Đề xuất các bước nâng cấp có cơ sở từ hạn chế đã phân tích ở Mục 4.5: (1) hoàn tất kiểm thử phần cứng thực tế và đo đáp ứng theo `Bảng 4.3`–`4.4`; (2) nâng cấp điều khiển vòng kín tốc độ (PI/PID số nguyên tận dụng 47,0% Flash và 84,8% RAM còn dư); (3) mở rộng giải mã Encoder 2×/4× bằng cách kích hoạt thêm `INT1` (`PD3`) nhằm tăng độ phân giải đo tốc độ thấp; (4) bổ sung lưu trữ tham số (`ENCODER_PPR`, cấu hình mặc định) vào EEPROM nội ATmega8.

---

### Tài liệu tham khảo và Phụ lục (≈ 4–5 trang)
- **Tài liệu tham khảo** (≈ 1 trang): Đánh số `[1]`, `[2]`, ... chuẩn IEEE (dựa trên `report/00_evidence_pack.md`, chỉ liệt kê nguồn có thực và đã trích dẫn trong bài).
- **Phụ lục A — Danh mục linh kiện đầy đủ (BOM)** (≈ 1,5 trang): `Bảng A.1` (Ký hiệu trên PCB, Tên/giá trị linh kiện, Kiểu đóng gói, Số lượng, Ghi chú / `[cần xác minh]` nếu chưa đọc hết schematic).
- **Phụ lục B — Ánh xạ thanh ghi ATmega8 và cấu trúc thư mục mã nguồn** (≈ 1,5–2 trang): `Bảng B.1` (Ánh xạ thanh ghi `TCCR1A`, `TCCR1B`, `OCR1A`, `OCR1B`, `MCUCR`, `GICR`, `ADMUX`, `ADCSRA`, `TWBR`, `TWSR`, `TWCR`, `TWDR`, `UBRRH`, `UBRRL`, `UCSRA`, `UCSRB`, `UCSRC`), kèm cây thư mục `firmware/` và `hardware/`.

---

## 3. Ma trận khớp Mục tiêu – Thiết kế – Kiểm chứng – Kết luận

| Mã MT | Mục tiêu cụ thể (Chương 1) | Thiết kế thực hiện (Chương 3) | Kiểm chứng / Đánh giá (Chương 4) | Điểm trả lời (Chương 5) |
|---|---|---|---|---|
| **MT1** | Thiết kế mạch nguyên lý và bo mạch in PCB 2 lớp hoàn chỉnh trên KiCad cho hệ thống ATmega8L-8P và DRV8872DDA, xuất được file sản xuất Gerber. | Mục 3.1, 3.2.1–3.2.3 (`Bảng 3.1`, `Hình 3.1`–`3.4`); thông số PCB 2 lớp 85,00 mm × 85,68 mm, 44 footprints, 415 tracks, 64 vias. | Mục 4.1 (`HuyThuan.zip`, `Hình 4.2` placeholder, kiểm tra DRC `[cần số liệu]`). | Mục 5.1: Xác nhận hoàn tất thiết kế PCB 2 lớp & Gerber; nêu bước hàn lắp/kiểm tra thực tế còn chờ. |
| **MT2** | Xây dựng cơ chế điều khiển động cơ DC bằng PWM 31,25 kHz, đảo chiều quay, tăng/giảm tốc mượt (ramp) và chuyển đổi linh hoạt giữa chế độ biến trở (`MODE_POT`) và nút nhấn (`MODE_BTN`). | Mục 3.3.1–3.3.4 (`Hình 3.5`, `Hình 3.6`, `Bảng 3.2`, `Bảng 3.4`, công thức `(3.1)`–`(3.2)`). | Mục 4.3 (`Bảng 4.3`: TC02–TC06, `Hình 4.3` placeholder đo sóng PWM thực tế `[cần số liệu]`). | Mục 5.1: Xác nhận hoàn thiện logic điều khiển PWM/ramp/2 chế độ trong firmware; chờ đo dạng sóng thực tế. |
| **MT3** | Thực hiện đo tốc độ động cơ qua Encoder (ngắt ngoài `INT0`) và đọc biến trở qua ADC có lọc số EMA. | Mục 3.3.4 (`motor_rpm_sample()`, `pot_read_pct()`, `POT_SMOOTH_SHIFT = 2`, `POT_DEADBAND_PCT = 2%`, `ENCODER_PPR = 330`). | Mục 4.3–4.4 (`Bảng 4.3`: TC09, `Bảng 4.4`, công thức `(4.1)`–`(4.2)`, `[cần số liệu: kết quả đo RPM]`). | Mục 5.1: Xác nhận hoàn thiện giải thuật đo xung và lọc EMA số nguyên; nêu hạn chế đếm 1 cạnh & cần hiệu chỉnh `ENCODER_PPR`. |
| **MT4** | Tích hợp giám sát đa kênh qua LCD 16×2 giao tiếp I2C (PCF8574T) và UART CLI, cùng cơ chế bảo vệ chốt lỗi phần cứng `~FAULT`. | Mục 3.3.3–3.3.4 (`Bảng 3.3`, `lcd_i2c.*`, `uart_cli.*`, `TWI_TIMEOUT_LOOPS = 2000`, logic khóa/xóa `FAULT`). | Mục 4.3 (`Bảng 4.3`: TC07, TC08, TC10, `Hình 4.4` placeholder `[cần số liệu]`). | Mục 5.1: Xác nhận thiết kế xong trình điều khiển TWI/UART tối ưu không dùng `<Wire.h>` và cơ chế bảo vệ `~FAULT`; chờ thử nghiệm thực tế. |
| **MT5** | Tối ưu firmware để biên dịch sạch, không cảnh báo, đáp ứng giới hạn tài nguyên ATmega8 và xây dựng kịch bản kiểm thử hệ thống. | Mục 3.3.1 (kiến trúc mô-đun, cấm `String`/`float`/`double`/`<Wire.h>`, chuỗi hằng `PROGMEM`). | Mục 4.2 (`Hình 4.1`, `Bảng 4.1`–`4.2`: Flash 4068/7680 B = 53,0%, RAM 156/1024 B = 15,2%, 0 cảnh báo); Mục 4.3–4.4 (bộ kịch bản kiểm thử). | Mục 5.1: Khẳng định đạt mục tiêu tối ưu bộ nhớ và an toàn mã nguồn; tóm lược định hướng đo thực nghiệm và nâng cấp vòng kín PID. |

---

## 4. Shared Registry (Bảng quy ước dùng chung)

### 4.1 Quy ước văn phong, xưng hô và gắn thẻ bằng chứng

1. **Cách xưng hô:** Dùng **"báo cáo"**, **"đề tài"**, **"hệ thống"**, **"nhóm thực hiện"** hoặc câu vô nhân xưng / thể bị động học thuật gọn gàng. **Không** dùng *"tôi"*, *"chúng tôi"*, *"em"*, *"mình"* tùy tiện.
2. **Định dạng số và đơn vị:** Dùng chuẩn SI; khoảng trắng không ngắt giữa số và đơn vị (`5 V`, `8 MHz`, `31,25 kHz`, `200 ms`, `85,00 mm`, `1024 B`). Dùng **dấu phẩy** làm dấu phân cách thập phân trong văn bản tiếng Việt (`53,0%`, `15,2%`, `2,5 s`, `1,35`). Giữ nguyên **dấu chấm** trong mã nguồn, cấu hình (`platformio.ini`, `config.h`) và tên file.
3. **Trình bày Hình, Bảng, Công thức:**
   - Tên **bảng** đặt **phía trên** bảng (ví dụ: *Bảng 3.1: Bảng phân công chân kết nối trên ATmega8L-8P*).
   - Tên **hình** đặt **phía dưới** hình (ví dụ: *Hình 3.1: Sơ đồ khối tổng thể hệ thống*).
   - Công thức đánh số theo chương `(2.1)`, `(3.1)`, giải thích đủ ký hiệu và đơn vị ở lần đầu.
   - Mọi hình, bảng và công thức phải được tham chiếu và phân tích trong thân bài.
4. **Quy ước gắn thẻ dữ liệu thiếu / cần kiểm chứng (bắt buộc giữ nguyên cú pháp ngoặc vuông):**
   - `[cần số liệu: mô tả đại lượng, đơn vị, điều kiện đo]` — dùng cho thông số thực nghiệm, kích thước/giá trị linh kiện, kết quả DRC hoặc phép đo chưa có.
   - `[cần xác minh]` — dùng cho chi tiết suy luận từ tài liệu chưa kiểm tra trực tiếp từ file gốc (ví dụ netlist/BOM đầy đủ hoặc giá trị điện trở/tụ cụ thể trên KiCad).
   - `[cần nguồn: loại tài liệu / datasheet / giáo trình]` — dùng cho luận cứ lý thuyết hoặc bảng so sánh chờ `academic-researcher` cung cấp trích dẫn IEEE.
5. **Quy ước khung ảnh placeholder:** Ghi rõ nhãn `Hình X.Y`, mô tả ngắn nội dung cần chụp/xuất, nguồn file (nếu có) và đặt trong khung ghi chú rõ ràng để người dùng chèn ảnh trước khi nộp.
6. **Chuẩn trích dẫn IEEE:** Trong bài dùng `[1]`, `[2], [3]`, `[1]–[4]`. Tuyệt đối không tạo DOI, năm xuất bản hay tên tác giả giả định; dùng `[cần nguồn: ...]` nếu chưa có trong `report/00_evidence_pack.md`.

### 4.2 Bảng thuật ngữ Việt – Anh chuẩn hóa

| Thuật ngữ tiếng Việt thống nhất | Thuật ngữ tiếng Anh gốc | Ghi chú / Cách gọi bị cấm |
|---|---|---|
| Vi điều khiển | Microcontroller | Dùng *vi điều khiển* hoặc *MCU* sau lần đầu; không viết *"vi xử lý"* thay cho ATmega8L-8P |
| IC cầu H / mạch cầu H | H-bridge driver / H-bridge | Không viết *"IC điều khiển H"* hay *"cầu chữ H"* lẫn lộn |
| Điều chế độ rộng xung | Pulse-Width Modulation (PWM) | Giới thiệu đầy đủ lần đầu, sau đó dùng *PWM* |
| Chu kỳ nhiệm vụ | Duty cycle | Thống nhất dùng *chu kỳ nhiệm vụ* (hoặc `duty cycle` trong ngoặc giải thích), không dùng *"hệ số lấp đầy"* lẫn lộn |
| Bộ mã hóa vòng quay | Rotary encoder (Encoder) | Sau lần đầu có thể gọi ngắn là *Encoder*; không dùng *"bộ đếm vòng"* thay cho cảm biến |
| Bộ chuyển đổi tương tự – số | Analog-to-Digital Converter (ADC) | Không gọi *"mạch số hóa"* |
| Lọc trung bình trượt hàm mũ | Exponential Moving Average (EMA) | Không gọi lẫn lộn *"lọc làm mịn động"* hay *"lọc trung bình có trọng số"* |
| Chống dội phím / nút nhấn | Button debouncing | Thống nhất *chống dội nút nhấn* |
| Tăng/giảm tốc theo đường dốc (tăng/giảm tốc mượt) | Ramping (Soft ramp) | Thống nhất *tăng/giảm tốc mượt* hoặc *ramp* |
| Chuyển chế độ bảo toàn giá trị ngõ ra | Bumpless transfer | Dùng kèm chú giải ngắn khi nhắc ở Chương 3 |
| Vùng chết | Deadband | Không dịch *"dải chết"* hay *"khoảng mù"* lẫn lộn |
| Chốt lỗi | Fault latch | Dùng thống nhất cho trạng thái `state.fault = 1` |
| Trình điều khiển mức thanh ghi | Bare-metal / Register-level driver | Không gọi *"driver gốc"* |
| Vòng lặp không chặn | Non-blocking loop | Không dùng *"vòng lặp không treo"* thay cho thuật ngữ chuyên môn |
| Giao diện dòng lệnh | Command-Line Interface (CLI) | Thống nhất *giao diện dòng lệnh UART* hoặc *UART CLI* |
| Mạch in | Printed Circuit Board (PCB) | Thống nhất *mạch in (PCB)* hoặc *bo mạch PCB* |
| Sơ đồ nguyên lý | Schematic | Không viết *"lược đồ điện"* lẫn lộn |
| Danh mục linh kiện | Bill of Materials (BOM) | Thống nhất *danh mục linh kiện (BOM)* |
| Điều khiển vòng hở | Open-loop control | Ghi rõ đề tài là *vòng hở có giám sát tốc độ*, không gọi nhầm là vòng kín |
| Chế độ thả trôi | Coast mode | Giải thích rõ cả hai ngõ `IN1`/`IN2` ở mức thấp (`0`/`0`) |
| Tín hiệu tích cực thấp / cao | Active-LOW / Active-HIGH | Ghi rõ mức logic (`LOW` = 0, `HIGH` = 1) khi dùng lần đầu |
| Điện trở kéo lên | Pull-up resistor | Không gọi *"điện trở treo nguồn"* |
| Bộ hẹn giờ / Bộ đếm | Timer/Counter | Giữ nguyên *Timer1* khi chỉ ngoại vi cụ thể của ATmega8 |
| Đường dẫn mạch | Track / Trace | Khi nói về thống kê PCB KiCad dùng *đường mạch (tracks)* |
| Lỗ xuyên liên kết lớp | Via | Thống nhất *lỗ xuyên (vias)* |
| Dấu chân linh kiện | Footprint | Thống nhất *dấu chân linh kiện (footprints)* |

### 4.3 Bảng từ viết tắt

| Viết tắt | Dạng đầy đủ (Anh / Việt) | Lần xuất hiện đầu (chương/mục) |
|---|---|---|
| **MCU** | Microcontroller Unit / Đơn vị vi điều khiển | Chương 1, Mục 1.1 |
| **PWM** | Pulse-Width Modulation / Điều chế độ rộng xung | Chương 1, Mục 1.1 |
| **ADC** | Analog-to-Digital Converter / Bộ chuyển đổi tương tự – số | Chương 1, Mục 1.2 |
| **I2C** | Inter-Integrated Circuit / Giao tiếp nối tiếp hai dây giữa các IC | Chương 1, Mục 1.2 |
| **TWI** | Two-Wire Interface / Giao diện hai dây (tên gọi của Atmel/Microchip cho I2C) | Chương 2, Mục 2.2 |
| **UART** | Universal Asynchronous Receiver-Transmitter / Bộ thu phát bất đồng bộ đa dụng | Chương 1, Mục 1.2 |
| **CLI** | Command-Line Interface / Giao diện dòng lệnh | Chương 1, Mục 1.2 |
| **ISR** | Interrupt Service Routine / Trình phục vụ ngắt | Chương 2, Mục 2.4 |
| **EMA** | Exponential Moving Average / Trung bình trượt hàm mũ | Chương 1, Mục 1.2 |
| **PCB** | Printed Circuit Board / Mạch in | Chương 1, Mục 1.1 |
| **BOM** | Bill of Materials / Danh mục linh kiện | Chương 3, Mục 3.2.2 (chi tiết tại Phụ lục A) |
| **ISP** | In-System Programming / Lập trình nạp trong mạch | Chương 3, Mục 3.2.1 |
| **DIP** | Dual In-line Package / Kiểu đóng gói cắm lỗ hai hàng chân | Chương 2, Mục 2.2 |
| **SMD** | Surface-Mount Device / Linh kiện dán bề mặt | Chương 2, Mục 2.3 |
| **UVLO** | Under-Voltage Lockout / Khóa bảo vệ khi sụt áp nguồn | Chương 2, Mục 2.3 |
| **OCP** | Over-Current Protection / Bảo vệ quá dòng | Chương 2, Mục 2.3 |
| **TSD** | Thermal Shutdown / Tự ngắt bảo vệ quá nhiệt | Chương 2, Mục 2.3 |
| **PPR** | Pulses Per Revolution / Số xung trên một vòng quay | Chương 2, Mục 2.4 |
| **RPM** | Revolutions Per Minute / Số vòng trên phút | Chương 1, Mục 1.2 |
| **LED** | Light-Emitting Diode / Đi-ốt phát quang | Chương 3, Mục 3.2.2 *(nếu mạch có LED hiển thị `[cần xác minh]`)* |
| **LCD** | Liquid Crystal Display / Màn hình tinh thể lỏng | Chương 1, Mục 1.2 |
| **BJT** | Bipolar Junction Transistor / Transistor lưỡng cực | Chương 2, Mục 2.3 |

*(Các viết tắt kỹ thuật bổ sung như `DRC`, `ERC`, `RAM`, `SRAM`, `FLASH`, `GND`, `VCC`, `AVCC`, `IDE` được giải nghĩa ngắn tại lần đầu xuất hiện trong bài nếu có dùng.)*

### 4.4 Bảng ký hiệu toán học và đơn vị SI

> Mỗi ký hiệu chỉ mang **một nghĩa duy nhất** trong toàn báo cáo. Khi trích dẫn tên hằng số mã nguồn (`F_CPU_HZ`, `ENCODER_PPR`, ...), đặt trong định dạng mã inline `` `...` ``.

| Ký hiệu | Ý nghĩa | Đơn vị SI / Thứ nguyên | Chương sử dụng |
|---|---|---|---|
| $f_{\text{CPU}}$ | Tần số xung nhịp hoạt động của vi điều khiển ATmega8 | Hz (MHz) | 2, 3, 4 |
| $f_{\text{PWM}}$ | Tần số sóng mang điều chế độ rộng xung | Hz (kHz) | 2, 3, 4 |
| $f_{\text{SCL}}$ | Tần số xung nhịp đường truyền TWI/I2C | Hz (kHz) | 2, 3 |
| $D$ | Chu kỳ nhiệm vụ PWM dạng tỷ lệ ($0 \le D \le 1$) | không thứ nguyên | 2 |
| $D_{\%}$ | Chu kỳ nhiệm vụ PWM dạng phần trăm ($0 \le D_{\%} \le 100$) | % | 3, 4 |
| $U_{\text{nguồn}}$ | Điện áp nguồn cấp tầng công suất động cơ | V | 2, 3 |
| $U_{\text{tb}}$ | Điện áp phần ứng trung bình cấp cho động cơ | V | 2 |
| $N$ | Hệ số chia tần (prescaler) của Timer1 | không thứ nguyên | 2 |
| $N_{\text{xung}}$ | Số xung đếm được từ kênh A Encoder trong cửa sổ lấy mẫu | xung | 2, 3, 4 |
| $\text{PPR}$ | Số xung trên mỗi vòng quay của Encoder (`ENCODER_PPR`) | xung/vòng | 2, 3, 4 |
| $T_s$ | Chu kỳ lấy mẫu đo tốc độ Encoder (`ENCODER_SAMPLE_MS`) | ms (hoặc s khi quy đổi) | 2, 3, 4 |
| $T_{\text{ramp}}$ | Chu kỳ cập nhật thuật toán tăng/giảm tốc (`RAMP_INTERVAL_MS`) | ms | 3 |
| $\Delta D$ | Bước thay đổi phần trăm PWM mỗi chu kỳ ramp (`RAMP_STEP_PCT`) | % | 3 |
| $t_{\text{ramp}}$ | Thời gian tăng tốc từ 0% đến 100% | s | 3, 4 |
| $x[k]$ | Giá trị mẫu ADC thô ở bước lấy mẫu thứ $k$ ($0 \dots 1023$) | mức lượng tử (LSb) | 2 |
| $y[k]$ | Giá trị ADC sau bộ lọc EMA ở bước $k$ | mức lượng tử (LSb) | 2 |
| $s$ | Hệ số dịch bit của bộ lọc EMA (`POT_SMOOTH_SHIFT`) | không thứ nguyên | 2, 3 |
| $\alpha$ | Hệ số trọng số của bộ lọc EMA ($\alpha = 2^{-s}$) | không thứ nguyên | 2 |
| $\text{OCR}$ | Giá trị nạp vào thanh ghi so sánh Timer1 (`OCR1A` hoặc `OCR1B`) | không thứ nguyên ($0 \dots 255$) | 3 |
| $\text{TWBR}$ | Giá trị thanh ghi tốc độ bit TWI trên ATmega8 | không thứ nguyên | 2, 3 |
| $\text{TWPS}$ | Bit chọn bộ chia tần TWI trong thanh ghi `TWSR` | không thứ nguyên | 2, 3 |
| $\text{UBRR}$ | Giá trị bộ chia tốc độ Baud UART trên ATmega8 | không thứ nguyên | 2, 3 |
| $\text{RPM}_{\text{đo}}$ | Tốc độ động cơ tính từ xung Encoder trong hệ thống | vòng/phút (RPM) | 4 |
| $\text{RPM}_{\text{chuẩn}}$ | Tốc độ động cơ đo bởi thiết bị tham chiếu chuẩn | vòng/phút (RPM) | 4 |
| $\Delta\text{RPM}_{\min}$ | Độ phân giải tốc độ tối thiểu ứng với 1 xung trong cửa sổ $T_s$ | vòng/phút (RPM) | 4 |
| $\delta$ | Sai số tương đối giữa tốc độ đo và tốc độ tham chiếu | % | 4 |

### 4.5 Bảng thông số phần cứng & phần mềm cố định đã kiểm chứng

> **Nguồn kiểm chứng:** Chỉ trích xuất chính xác từ `hardware/hardware.kicad_pcb`, `hardware/HuyThuan_Gerber/HuyThuan.zip`, `firmware/platformio.ini`, `firmware/include/config.h`, `firmware/src/*.cpp`, `.tmp/01_edited_atmega8_motor_firmware.md` và `.tmp/02_report_markdown_docx_plan.md`. Tuyệt đối không tự thêm thông số khác.

#### A. Thông số phần cứng và bố trí PCB

| Thông số | Giá trị cố định | Đơn vị | Điều kiện / Nguồn kiểm chứng |
|---|---|---|---|
| Vi điều khiển chính | ATmega8L-8P (kiểu chân DIP-28) | — | `config.h`, đề tài |
| IC điều khiển cầu H | DRV8872DDA | — | Đề tài (`[cần xác minh: giá trị dòng/áp thiết kế thực tế từ schematic]`) |
| Số lớp mạch in PCB | 2 lớp (`F.Cu`, `B.Cu`) | lớp | `hardware/hardware.kicad_pcb` |
| Kích thước bo mạch PCB | 85,00 × 85,68 | mm | `hardware/hardware.kicad_pcb` |
| Số dấu chân linh kiện (footprints) | 44 | footprint | `hardware/hardware.kicad_pcb` |
| Số đường mạch (tracks) | 415 | đường | `hardware/hardware.kicad_pcb` |
| Số lỗ xuyên (vias) | 64 | via | `hardware/hardware.kicad_pcb` |
| Gói xuất sản xuất Gerber | `hardware/HuyThuan_Gerber/HuyThuan.zip` | — | Đã tồn tại trong repo |
| Điện áp cấp nguồn động cơ & nguồn logic | `[cần số liệu: điện áp V, dòng tối đa A, IC ổn áp]` | V / A | Chưa đọc schematic/datasheet |
| Độ rộng đường mạch công suất / tín hiệu | `[cần số liệu: độ rộng mm, độ dày đồng oz]` | mm / oz | Chưa trích xuất từ PCB |
| Kết quả kiểm tra ERC / DRC trên KiCad | `[cần số liệu: số lỗi, số cảnh báo]` | — | Chưa chạy/lưu báo cáo |

#### B. Ánh xạ chân ATmega8L-8P đã xác thực từ firmware

| Tín hiệu / Hằng số | Chân MCU | Chức năng / Mức tích cực | Nguồn |
|---|---|---|---|
| `ENC_A_PIN` | `PD2` (`INT0`) | Kênh A Encoder — ngắt ngoài cạnh lên (`ISC01=1`, `ISC00=1`), kéo lên ngoài | `config.h`, `motor_control.cpp` |
| `ENC_B_PIN` | `PD3` *(ghi chú `INT1` nhưng firmware chỉ đọc mức GPIO)* | Kênh B Encoder — đọc chiều quay trong `ISR(INT0_vect)`, kéo lên ngoài | `config.h`, `motor_control.cpp` |
| `MOTOR_FAULT_PIN` | `PD4` | Báo lỗi từ DRV8872 `~FAULT`, tích cực thấp (active-LOW), kéo lên ngoài | `config.h`, `motor_control.cpp` |
| `BTN_BACK_PIN` | `PD5` | Nút nhấn quay lùi, active-HIGH, `INPUT` không bật pull-up nội | `config.h` |
| `BTN_STOP_PIN` | `PD6` | Nút nhấn dừng / giữ đổi chế độ, active-HIGH, `INPUT` không bật pull-up nội | `config.h` |
| `BTN_FWD_PIN` | `PD7` | Nút nhấn quay tới, active-HIGH, `INPUT` không bật pull-up nội | `config.h` |
| `MOTOR_IN1_PIN` | `PB1` (`OC1A`) | Điều khiển cầu H ngõ vào `IN1` (PWM khi quay tới) | `config.h`, `motor_control.cpp` |
| `MOTOR_IN2_PIN` | `PB2` (`OC1B`) | Điều khiển cầu H ngõ vào `IN2` (PWM khi quay lùi) | `config.h`, `motor_control.cpp` |
| `POT_ADC_CH` | `PC0` (`ADC0`) | Ngõ vào analog từ biến trở điều tốc (tham chiếu `AVcc`) | `config.h`, `motor_control.cpp` |
| Giao tiếp TWI/I2C & UART | `PC4`/`PC5` (SDA/SCL), `PD0`/`PD1` (RXD/TXD) | Chân phần cứng mặc định ATmega8 (cấu hình trực tiếp qua thanh ghi) | `[cần xác minh trên schematic]` |

#### C. Thông số cấu hình firmware & môi trường biên dịch

| Thông số | Giá trị cố định | Đơn vị | Điều kiện / Nguồn |
|---|---|---|---|
| Nền tảng / Board / Core | PlatformIO `atmelavr` / `ATmega8` / `MiniCore` (`standard`) | — | `platformio.ini` |
| Phương thức nạp | `avrdude`, `-patmega8`, `-cstk500v1`, `19200` bps, `COM15` | bps | `platformio.ini` |
| Tần số CPU (`F_CPU_HZ`) | 8 000 000 (8 MHz) | Hz | `platformio.ini`, `config.h` |
| Chế độ PWM Timer1 | 8-bit Fast PWM (`WGM12:0 = 5`), prescaler `clk/1` | — | `motor_control.cpp` |
| Tần số PWM (`OC1A` / `OC1B`) | 31,25 | kHz | `8 MHz / 256` (`motor_control.cpp`) |
| Xung nhịp ADC | 62,5 (tham chiếu `AVcc`, chia tần `clk/128`) | kHz | `motor_control.cpp` |
| Vùng chết biến trở (`POT_DEADBAND_PCT`) | 2 | % | `motor_control.cpp` |
| Hệ số lọc EMA (`POT_SMOOTH_SHIFT`) | 2 ($\alpha = 1/4$) | — | `config.h` |
| Địa chỉ I2C LCD (`LCD_I2C_ADDR`) | `0x20` (PCF8574T, `A0=A1=A2=GND`) | — | `config.h` |
| Tốc độ TWI/I2C | 100 (`TWBR = 32`, `TWSR = 0`, prescaler = 1) | kHz | `lcd_i2c.cpp` |
| Giới hạn vòng chờ TWI (`TWI_TIMEOUT_LOOPS`) | 2000 | vòng lặp | `lcd_i2c.cpp` |
| Ánh xạ chân PCF8574T → LCD | `P0=RS`, `P1=RW`, `P2=E`, `P3=BL`, `P4..P7=D4..D7` | — | `lcd_i2c.cpp` |
| Cấu hình UART (`UART_BAUD`) | 9600, khung 8N1 (`UBRRH=0`, `UBRRL=51`, `U2X=0`) | bps | `config.h`, `uart_cli.cpp` |
| Bộ đệm dòng lệnh UART (`UART_LINE_MAX`) | 24 | byte | `uart_cli.cpp` |
| Tập lệnh UART CLI | `F`, `B`, `S`, `M`, `V <n>` (`-100..100`), `L`, `C`, `H` / `?` | — | `uart_cli.cpp` |
| Số xung Encoder cấu hình (`ENCODER_PPR`) | 330 | xung/vòng | `config.h` (cần chỉnh theo động cơ thực) |
| Đảo dấu tốc độ Encoder (`ENCODER_INVERT_DIR`) | 0 | — | `config.h` |
| Chu kỳ đo Encoder (`ENCODER_SAMPLE_MS`) | 200 | ms | `config.h` |
| Thời gian chống dội nút (`BTN_DEBOUNCE_MS`) | 30 | ms | `config.h` |
| Thời gian giữ nút dừng đổi chế độ (`BTN_STOP_HOLD_MS`) | 1500 | ms | `config.h` |
| Chu kỳ cập nhật ramp (`RAMP_INTERVAL_MS`) | 50 | ms | `config.h` |
| Bước ramp (`RAMP_STEP_PCT`) | 2 (tương ứng 0–100% trong 2,5 s) | % | `config.h` |
| Chu kỳ làm tươi LCD (`LCD_REFRESH_MS`) | 200 | ms | `config.h` |
| Chu kỳ xuất log UART (`UART_LOG_INTERVAL_MS`) | 500 | ms | `config.h` |
| Chế độ khởi động mặc định | `MODE_POT`, `pot_dir = DIR_STOP`, `log_enabled = 1` | — | `main.cpp` |
| Dung lượng Flash đã dùng | 4068 / 7680 (53,0%) | B | `.tmp/01_edited_atmega8_motor_firmware.md` |
| Dung lượng RAM đã dùng | 156 / 1024 (15,2%) | B | `.tmp/01_edited_atmega8_motor_firmware.md` |
| Cảnh báo biên dịch / mã thoát | 0 cảnh báo / `exit code 0` (SUCCESS) | — | `.tmp/01_edited_atmega8_motor_firmware.md` |
| Quét token cấm (`String`, `float`, `double`, `<Wire.h>`) | Rỗng (không vi phạm) | — | `.tmp/01_edited_atmega8_motor_firmware.md` |

#### D. Lưu ý kỹ thuật quan trọng cho các tác giả viết chương

- **Phân biệt rõ Encoder 1 cạnh vs 4× quadrature:** Dù `config.h` có chú thích `// INT1` bên cạnh `ENC_B_PIN` (`PD3`), mã nguồn `motor_control.cpp` hiện chỉ kích hoạt ngắt ngoài **`INT0` (`PD2`) cạnh lên** và đọc mức logic của `PD3` trong `ISR(INT0_vect)`. Tác giả không được mô tả nhầm hệ thống đang giải mã 4× quadrature.
- **Chi tiết nội bộ `buttons.cpp`:** File này chưa trích xuất ở bảng trên; tác giả Chương 3 cần đọc trực tiếp `firmware/src/buttons.cpp` và `firmware/include/buttons.h` trước khi mô tả logic máy trạng thái chống dội và nhận diện nhấn ngắn/nhấn giữ nút nhấn.
- **Danh sách 4 hình sinh tự động** (khớp `tools/generate_figures.py` và `report/figures/`):
  - `Hình 3.1` → `figures/fig_01_system_block.png`
  - `Hình 3.5` → `figures/fig_02_firmware_flow.png`
  - `Hình 3.6` → `figures/fig_03_mode_state_machine.png`
  - `Hình 4.1` → `figures/fig_04_memory_usage.png`
- **Danh sách hình placeholder** (khung chèn ảnh thủ công): `Hình 2.1`, `Hình 2.2`, `Hình 3.2`, `Hình 3.3`, `Hình 3.4`, `Hình 4.2`, `Hình 4.3`, `Hình 4.4`.
