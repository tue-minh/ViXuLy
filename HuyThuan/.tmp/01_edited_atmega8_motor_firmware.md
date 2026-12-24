# Changelog: Firmware ATmega8 điều khiển động cơ (PlatformIO / MiniCore)

## 1. Tóm tắt thay đổi & phân bố theo mức độ ưu tiên

- **P1 (claude-code Level 1):** `config.h`, `motor_control.*`, `buttons.*`, `main.cpp`. Bao gồm cả vá lỗi Gate 2: MODE_POT trả về 0..100% theo chiều chọn bằng nút, cạnh lên `fwd_press`/`back_press`, và lệnh UART `V <n>` tự chuyển sang `MODE_BTN`.
- **P2 (command-code Level 2):** `lcd_i2c.*`, `uart_cli.*`.

## 2. Danh sách file & hàm đã tạo/sửa

- `firmware/include/config.h` — hằng số thời gian/tinh chỉnh, bitmask chân, `enum ControlMode/MotorDir/UartCmdType`, struct `SystemState`/`UartCmd`.
- `firmware/include/motor_control.h`, `firmware/src/motor_control.cpp` — `motor_init()`, `motor_drive()`, `motor_fault_active()`, `motor_rpm_sample()`, `pot_read_pct()`.
- `firmware/include/buttons.h`, `firmware/src/buttons.cpp` — `buttons_init()`, `buttons_update()` (debounce 30 ms, cạnh lên, giữ nút).
- `firmware/src/main.cpp` — `setup()`, `loop()`, `apply_cmd()`, `btn_nudge()`.
- `firmware/include/lcd_i2c.h`, `firmware/src/lcd_i2c.cpp` — `lcd_i2c_init()`, `lcd_i2c_update()`.
- `firmware/include/uart_cli.h`, `firmware/src/uart_cli.cpp` — `uart_init()`, `uart_poll_cmd()`, `uart_log_state()`, `uart_print_help()`, `uart_print_event()`.

## 3. Lệnh kiểm tra & kết quả thực tế

- Lệnh: `C:\Users\nguye\.platformio\penv\Scripts\pio.exe run -d firmware`
- Kết quả: **SUCCESS** (exit code 0, không lỗi biên dịch/liên kết).
- RAM: 156/1024 B (15.2%).
- Flash: 4068/7680 B (53.0%).
- Cảnh báo: 0 (zero warnings).
- Quét token cấm (`String`, `float`, `double`, `<Wire.h>`): rỗng (empty).

## 4. Đề xuất / lưu ý / bước tiếp theo

- Chỉnh `ENCODER_PPR` theo động cơ thực tế.
- Nạp firmware qua COM15.
- Kiểm tra cực tính encoder `ENCODER_INVERT_DIR`.
- Lưu ý DRV8872 UVLO nếu chưa cấp nguồn động cơ.
