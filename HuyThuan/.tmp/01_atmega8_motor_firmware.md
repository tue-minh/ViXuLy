# Plan 01: ATmega8 Motor Control Firmware (PlatformIO / MiniCore)

## Objective
Build a compact, reliable, non-blocking C/C++ firmware in `firmware/` for `ATmega8L-8P` (8 MHz, 8 KB Flash, 1 KB SRAM) based strictly on `hardware/hardware.kicad_sch`, supporting 3 active-HIGH push buttons, potentiometer & signed-ramp speed modes, DRV8872DDA Timer1 PWM + fault protection, INT0/INT1 encoder RPM measurement, hardware-TWI PCF8574T LCD1602 display, and 9600-bps UART telemetry & command control.

## Verified Context
- **Build environment (`firmware/platformio.ini`, DO NOT MODIFY):**
  - `platform = atmelavr`, `framework = arduino`, `board = ATmega8`, `board_build.core = MiniCore`, `board_build.variant = standard`, `board_build.f_cpu = 8000000L`, `upload_port = COM15`
  - PlatformIO CLI: `C:\Users\nguye\.platformio\penv\Scripts\pio.exe` (v6.2.0)
- **Hardware Pinout (`U1 = ATmega8L-8P` DIP-28 @ 8 MHz, verified from `hardware/hardware.kicad_sch`):**
  - `PD0` (pin 2): UART RX (`J3.3`)
  - `PD1` (pin 3): UART TX (`J3.2`)
  - `PD2` (pin 4, `INT0`): Encoder Channel A (`J1.4`, external 4.7k pull-up `R8`) → `INPUT`
  - `PD3` (pin 5, `INT1`): Encoder Channel B (`J1.5`, external 4.7k pull-up `R7`) → `INPUT`
  - `PD4` (pin 6): `DRV8872DDA ~FAULT` (active-LOW, external 10k pull-up `R6`) → `INPUT`
  - `PD5` (pin 11): `Run_Backward1` button (active-HIGH, open/high-Z input, NO internal pull-up)
  - `PD6` (pin 12): `Stop1` button (active-HIGH, open/high-Z input, NO internal pull-up)
  - `PD7` (pin 13): `Run_Forward1` button (active-HIGH, open/high-Z input, NO internal pull-up)
  - `PB1` (pin 15, `OC1A`): `TIM1_A` → `U4.3 (DRV8872 IN1)`
  - `PB2` (pin 16, `OC1B`): `TIM1_B` → `U4.2 (DRV8872 IN2)`
  - `PC0` (pin 23, `ADC0`): `RV1` (10k speed pot) + `C6` (100nF)
  - `PC4` (pin 27, `SDA`) & `PC5` (pin 28, `SCL`): TWI/I2C to `U3 (PCF8574T)` at 7-bit address `0x20` (`A0=A1=A2=GND`), external 4.7k pull-ups `R5, R3`.
  - `U3 (PCF8574T)` → `DS1 (WC1602A)`: `P0=RS`, `P1=RW`, `P2=E`, `P3=Backlight` (HIGH=ON via NPN `Q1 SS8050`), `P4..P7=D4..D7`.
- **ATmega8 Register Reminders (do NOT use ATmega328P names):**
  - External interrupt `INT0`: `MCUCR` (`ISC01`, `ISC00`), `GICR` (`INT0`). (NOT `EICRA`/`EIMSK`.)
  - USART0: `UBRRH`, `UBRRL`, `UCSRA`, `UCSRB`, `UCSRC` (must set `URSEL` bit when writing `UCSRC`), `UDR`.
  - TWI: `TWBR`, `TWSR`, `TWCR`, `TWDR`.
  - Timer1: `TCCR1A`, `TCCR1B`, `OCR1A`, `OCR1B`.
  - Do NOT touch `Timer0` (MiniCore uses it for `millis()`).

## Shared Contracts (Exact Types & Signatures)

### `firmware/include/config.h` (owned by P1 `claude-code`)
```cpp
#pragma once
#include <stdint.h>

// Timing & tuning constants
#define F_CPU_HZ              8000000UL
#define UART_BAUD             9600UL
#define LCD_I2C_ADDR          0x20    // PCF8574T (A0=A1=A2=GND)
#define ENCODER_PPR           330L    // Pulses per revolution (edit for your motor)
#define ENCODER_INVERT_DIR    0       // Set 1 to flip RPM sign
#define ENCODER_SAMPLE_MS     200UL
#define BTN_DEBOUNCE_MS       30UL
#define BTN_STOP_HOLD_MS      1500UL
#define RAMP_INTERVAL_MS      50UL
#define RAMP_STEP_PCT         2       // +/-2% per 50ms => 0..100% in 2.5s
#define LCD_REFRESH_MS        200UL
#define UART_LOG_INTERVAL_MS  500UL
#define POT_SMOOTH_SHIFT      2       // EMA alpha = 1/4

// Port/pin bitmasks (ATmega8L-8P DIP-28)
#define ENC_A_PIN             PD2     // INT0
#define ENC_B_PIN             PD3     // INT1
#define MOTOR_FAULT_PIN       PD4     // active-LOW
#define BTN_BACK_PIN          PD5     // active-HIGH, INPUT (no pull-up)
#define BTN_STOP_PIN          PD6     // active-HIGH, INPUT (no pull-up)
#define BTN_FWD_PIN           PD7     // active-HIGH, INPUT (no pull-up)
#define MOTOR_IN1_PIN         PB1     // OC1A
#define MOTOR_IN2_PIN         PB2     // OC1B
#define POT_ADC_CH            0       // PC0 / ADC0

enum ControlMode : uint8_t {
    MODE_POT = 0,
    MODE_BTN = 1
};

enum MotorDir : uint8_t {
    DIR_STOP = 0,
    DIR_FWD  = 1,
    DIR_REV  = 2
};

struct SystemState {
    ControlMode mode;
    MotorDir    dir;
    int8_t      signed_pct;     // -100..+100 (effective command in MODE_BTN, signed target in MODE_POT)
    uint8_t     duty_pct;       // 0..100 (actual PWM magnitude applied to motor)
    int16_t     rpm;            // measured signed RPM from encoder
    uint8_t     fault;          // 1 if DRV8872 ~FAULT triggered (latched until cleared or pin HIGH + command)
    uint8_t     log_enabled;    // 1 if periodic UART log is active
};

enum UartCmdType : uint8_t {
    CMD_NONE = 0,
    CMD_FWD,
    CMD_BACK,
    CMD_STOP,
    CMD_TOGGLE_MODE,
    CMD_SET_SPEED,
    CMD_TOGGLE_LOG,
    CMD_CLEAR_FAULT,
    CMD_HELP
};

struct UartCmd {
    UartCmdType type;
    int8_t      value;          // -100..+100 for CMD_SET_SPEED
};
```

### `firmware/include/lcd_i2c.h` (owned by P2 `command-code`)
```cpp
#pragma once
#include <stdint.h>
#include "config.h"

void lcd_i2c_init(void);
void lcd_i2c_update(const SystemState *state);
```
- Uses direct ATmega8 hardware TWI registers (`TWBR = 32`, `TWSR = 0` for 100 kHz @ 8 MHz) with bounded polling timeout so missing LCD never blocks MCU.
- `PCF8574T` nibble map: `P0=RS`, `P1=RW(0)`, `P2=E`, `P3=BL(1)`, `P4..P7=D4..D7`.
- `lcd_i2c_update()` writes two fixed 16-char lines (no `clear()` flicker):
  - Line 0 (`0x80`): `M:POT D:FWD 075%` (`POT`/`BTN`; `STP`/`FWD`/`REV`/`FLT` when `fault==1`; 3-digit `duty_pct` zero-padded + `%`).
  - Line 1 (`0xC0`): `SPD: +0125 RPM  ` (sign `+`/`-`, 4-digit abs `rpm` clamped to `9999`).

### `firmware/include/uart_cli.h` (owned by P2 `command-code`)
```cpp
#pragma once
#include <stdint.h>
#include "config.h"

void    uart_init(void);
uint8_t uart_poll_cmd(UartCmd *out_cmd);
void    uart_log_state(const SystemState *state);
void    uart_print_help(void);
void    uart_print_event(const char *msg);
```
- Direct ATmega8 USART0 registers at `9600` bps (`8N1`, 8 MHz: `UBRRH = 0, UBRRL = 51` or `U2X=1, UBRRL=103`), non-blocking RX polling (line buffer `24` bytes, terminates on `\r`/`\n`, ignores empty lines).
- Commands (case-insensitive):
  - `F` → `CMD_FWD`
  - `B` → `CMD_BACK`
  - `S` → `CMD_STOP`
  - `M` → `CMD_TOGGLE_MODE`
  - `V <int>` → `CMD_SET_SPEED`, `value` clamped to `-100..100`
  - `L` → `CMD_TOGGLE_LOG`
  - `C` → `CMD_CLEAR_FAULT`
  - `H` or `?` → `CMD_HELP`
- `uart_log_state()` outputs: `MODE=POT DIR=FWD PWM=75% RPM=125 FLT=0\r\n` (use `BTN`/`STP`/`REV` accordingly).
- Store constant help/prefix strings in Flash (`PSTR()` / `PROGMEM`) to save SRAM.

## Allowed Files (Scope Lock — Disjoint)
- **P1 (`claude-code` Level 1: `--model sonnet --effort high`):**
  - `firmware/include/config.h`
  - `firmware/include/motor_control.h`
  - `firmware/src/motor_control.cpp`
  - `firmware/include/buttons.h`
  - `firmware/src/buttons.cpp`
  - `firmware/src/main.cpp`
- **P2 (`command-code` Level 2: `deepseek/deepseek-v4.1-flash --effort high`):**
  - `firmware/include/lcd_i2c.h`
  - `firmware/src/lcd_i2c.cpp`
  - `firmware/include/uart_cli.h`
  - `firmware/src/uart_cli.cpp`
- **Forbidden:** Do NOT edit `firmware/platformio.ini`, any file under `hardware/`, or any file outside your assigned set.

## Constraints
- **Zero Hallucination:** Use only verified ATmega8 registers and confirmed pin assignments above.
- **ATmega8 Resource Budget (8 KB Flash / 1 KB SRAM):** NO `String` class, NO `float`/`double`, NO `<Wire.h>`, NO external libraries. Use fixed `char` buffers and integer math (`int16_t`/`int32_t`).
- **Anti-AI-Slop:** Flat, direct, idiomatic C/C++; no micro-helpers or unnecessary wrapper layers.
- **Git Protection:** Never run `git commit` or `git push`.

## Atomic Tasks
- [ ] `[P1: claude-code Level 1]` Create `firmware/include/config.h` matching the Shared Contract above.
- [ ] `[P1: claude-code Level 1]` Create `firmware/include/motor_control.h` & `firmware/src/motor_control.cpp`: Timer1 8-bit Fast PWM (`OC1A/PB1`, `OC1B/PB2`, prescaler 1 = 31.25 kHz), `~FAULT` (`PD4`, `INPUT` no pull-up), `INT0/PD2` rising-edge ISR reading `PD3` for signed tick counter, atomic 200 ms RPM calculation (`int32_t` math), and direct ADC0 reader with EMA shift smoothing.
- [ ] `[P1: claude-code Level 1]` Create `firmware/include/buttons.h` & `firmware/src/buttons.cpp`: `PD5/PD6/PD7` configured as `INPUT` (no internal pull-up, active-HIGH), 30 ms debounce, edge events (press/short-release), hold detection (`STOP >= 1500 ms` triggers mode toggle once per hold and suppresses stop-on-release; `FWD`/`BACK` return held state for ramping).
- [ ] `[P1: claude-code Level 1]` Create `firmware/src/main.cpp`: Arduino `setup()`/`loop()` integrating all modules cleanly with non-blocking `millis()` scheduling (`ENCODER_SAMPLE_MS`, `RAMP_INTERVAL_MS`, `LCD_REFRESH_MS`, `UART_LOG_INTERVAL_MS`). Handle both `MODE_POT` and `MODE_BTN` (signed ramping `-100..+100`), `~FAULT` shutdown, and all `UartCmd` events.
- [ ] `[P2: command-code Level 2]` Create `firmware/include/lcd_i2c.h` & `firmware/src/lcd_i2c.cpp`: Direct hardware TWI driver for `PCF8574T @ 0x20` + HD44780 4-bit LCD1602 with timeout protection, backlight ON, and flicker-free fixed 16-char line updates.
- [ ] `[P2: command-code Level 2]` Create `firmware/include/uart_cli.h` & `firmware/src/uart_cli.cpp`: Direct ATmega8 USART0 driver (9600 8N1), non-blocking line parser returning `UartCmd`, `PROGMEM` help string, and compact state telemetry formatter (no `sprintf`, no `String`, no `float`).

## Verification Checklist
- Run `C:\Users\nguye\.platformio\penv\Scripts\pio.exe run -d firmware`
- Expected:
  - Exit code `0`, no compile errors or linker errors.
  - Flash usage `< 8192 bytes` (target `< 6500 bytes`).
  - RAM usage `< 1024 bytes` (target `< 512 bytes`).
- Audit changed files with `git status` and ensure no `String`, `float`, `double`, or `<Wire.h>` usage anywhere in `firmware/`.
