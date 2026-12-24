#pragma once
#include <stdint.h>
#include "config.h"

void lcd_i2c_init(void);
void lcd_i2c_update(const SystemState *state);
