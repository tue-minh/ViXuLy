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
