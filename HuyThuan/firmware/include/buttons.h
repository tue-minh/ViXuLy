#pragma once
#include <stdint.h>
#include "config.h"

struct ButtonEvents {
    uint8_t fwd_held;       // debounced level: FWD pressed
    uint8_t back_held;      // debounced level: BACK pressed
    uint8_t fwd_press;      // 1 for one call: debounced FWD rising edge
    uint8_t back_press;     // 1 for one call: debounced BACK rising edge
    uint8_t stop_short;    // 1 for one call: STOP released before BTN_STOP_HOLD_MS
    uint8_t mode_toggle;    // 1 for one call: STOP held for BTN_STOP_HOLD_MS (once per hold)
};

void buttons_init(void);
void buttons_update(ButtonEvents *ev);  // call every loop()
