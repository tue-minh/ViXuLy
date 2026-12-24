#include <Arduino.h>
#include "config.h"
#include "buttons.h"

#define BTN_MASK ((1 << BTN_FWD_PIN) | (1 << BTN_BACK_PIN) | (1 << BTN_STOP_PIN))

static uint8_t  stable;         // debounced pressed bits (PORTD bit layout)
static uint8_t  last_raw;
static uint32_t raw_changed_ms;
static uint32_t stop_down_ms;
static uint8_t  stop_hold_fired;

void buttons_init(void)
{
    // Active-HIGH buttons, board has the pull-downs: no internal pull-up
    DDRD  &= ~BTN_MASK;
    PORTD &= ~BTN_MASK;
}

void buttons_update(ButtonEvents *ev)
{
    uint32_t now = millis();
    uint8_t raw = PIND & BTN_MASK;
    uint8_t prev = stable;

    ev->stop_short = 0;
    ev->mode_toggle = 0;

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

    uint8_t pressed = stable & ~prev;
    ev->fwd_press  = (pressed & (1 << BTN_FWD_PIN)) != 0;
    ev->back_press = (pressed & (1 << BTN_BACK_PIN)) != 0;
    ev->fwd_held  = (stable & (1 << BTN_FWD_PIN)) != 0;
    ev->back_held = (stable & (1 << BTN_BACK_PIN)) != 0;
}
