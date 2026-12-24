#include <Arduino.h>
#include "config.h"
#include "motor_control.h"
#include "buttons.h"
#include "lcd_i2c.h"
#include "uart_cli.h"

static SystemState state;
static int8_t out;          // signed PWM percent currently applied to the motor
static int8_t btn_target;   // MODE_BTN ramp target
static MotorDir pot_dir = DIR_STOP;     // MODE_POT direction; pot sets the magnitude
static uint32_t t_rpm, t_ramp, t_lcd, t_log;

static void btn_nudge(int8_t delta)
{
    int16_t t = btn_target + delta;
    btn_target = t > 100 ? 100 : (t < -100 ? -100 : t);
}

static void apply_cmd(UartCmdType type, int8_t value)
{
    switch (type) {
    case CMD_FWD:
    case CMD_BACK:
        if (state.fault) {
            uart_print_event("IGNORED");
        } else if (state.mode == MODE_POT) {
            pot_dir = (type == CMD_FWD) ? DIR_FWD : DIR_REV;
        } else {
            btn_target = (type == CMD_FWD) ? 100 : -100;
        }
        break;
    case CMD_SET_SPEED:
        if (state.fault) {
            uart_print_event("IGNORED");
        } else {
            state.mode = MODE_BTN;
            btn_target = value > 100 ? 100 : (value < -100 ? -100 : value);
        }
        break;
    case CMD_STOP:
        pot_dir = DIR_STOP;
        out = 0;
        btn_target = 0;
        motor_drive(0);
        break;
    case CMD_TOGGLE_MODE:
        if (state.mode == MODE_POT) {
            state.mode = MODE_BTN;
            btn_target = out;
        } else {
            state.mode = MODE_POT;
            pot_dir = out > 0 ? DIR_FWD : (out < 0 ? DIR_REV : DIR_STOP);
        }
        uart_print_event(state.mode == MODE_POT ? "MODE POT" : "MODE BTN");
        break;
    case CMD_TOGGLE_LOG:
        state.log_enabled ^= 1;
        break;
    case CMD_CLEAR_FAULT:
        if (state.fault && !motor_fault_active()) {
            state.fault = 0;
            uart_print_event("FAULT CLEARED");
        }
        break;
    case CMD_HELP:
        uart_print_help();
        break;
    default:
        break;
    }
}

void setup()
{
    state.mode = MODE_POT;      // power up stopped: pot_dir = DIR_STOP until FWD/BACK
    state.log_enabled = 1;

    motor_init();
    buttons_init();
    lcd_i2c_init();
    uart_init();
    uart_print_help();
}

void loop()
{
    uint32_t now = millis();
    ButtonEvents b;
    UartCmd cmd;

    // ~FAULT: cut the motor immediately and latch
    if (!state.fault && motor_fault_active()) {
        state.fault = 1;
        pot_dir = DIR_STOP;
        out = 0;
        btn_target = 0;
        motor_drive(0);
        uart_print_event("FAULT");
    }

    buttons_update(&b);

    // FWD and BACK pressed together cancel out; both are ignored while faulted
    if (!state.fault && b.fwd_press != b.back_press) {
        if (state.mode == MODE_POT) {
            pot_dir = b.fwd_press ? DIR_FWD : DIR_REV;
        } else {
            btn_nudge(b.fwd_press ? RAMP_STEP_PCT : -RAMP_STEP_PCT);
        }
    }
    if (b.mode_toggle) apply_cmd(CMD_TOGGLE_MODE, 0);
    if (b.stop_short) {
        apply_cmd(CMD_STOP, 0);
        apply_cmd(CMD_CLEAR_FAULT, 0);
    }

    cmd.type = CMD_NONE;
    cmd.value = 0;
    if (uart_poll_cmd(&cmd)) apply_cmd(cmd.type, cmd.value);

    if (now - t_rpm >= ENCODER_SAMPLE_MS) {
        t_rpm += ENCODER_SAMPLE_MS;
        state.rpm = motor_rpm_sample();
    }

    if (now - t_ramp >= RAMP_INTERVAL_MS) {
        t_ramp += RAMP_INTERVAL_MS;

        uint8_t pot = pot_read_pct();           // sampled every tick to keep the EMA current
        int8_t goal;

        if (state.fault) {
            goal = 0;
            state.signed_pct = 0;
        } else if (state.mode == MODE_POT) {
            goal = (pot_dir == DIR_FWD) ? (int8_t)pot : (pot_dir == DIR_REV) ? -(int8_t)pot : 0;
            state.signed_pct = goal;
        } else {
            // holding FWD/BACK keeps pushing the target one step per tick
            if (b.fwd_held && !b.back_held) btn_nudge(RAMP_STEP_PCT);
            else if (b.back_held && !b.fwd_held) btn_nudge(-RAMP_STEP_PCT);
            goal = btn_target;
        }

        if (out < goal) {
            out += RAMP_STEP_PCT;
            if (out > goal) out = goal;
        } else if (out > goal) {
            out -= RAMP_STEP_PCT;
            if (out < goal) out = goal;
        }

        if (state.mode == MODE_BTN) state.signed_pct = out;
        motor_drive(out);
        state.duty_pct = out < 0 ? -out : out;
        state.dir = out > 0 ? DIR_FWD : (out < 0 ? DIR_REV : DIR_STOP);
    }

    if (now - t_lcd >= LCD_REFRESH_MS) {
        t_lcd += LCD_REFRESH_MS;
        lcd_i2c_update(&state);
    }

    if (now - t_log >= UART_LOG_INTERVAL_MS) {
        t_log += UART_LOG_INTERVAL_MS;
        if (state.log_enabled) uart_log_state(&state);
    }
}
