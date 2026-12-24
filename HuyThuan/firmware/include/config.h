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
