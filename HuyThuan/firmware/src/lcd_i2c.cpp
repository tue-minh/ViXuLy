#include "lcd_i2c.h"
#include <avr/io.h>

#ifndef F_CPU
#define F_CPU F_CPU_HZ
#endif

#include <util/delay.h>

// PCF8574T output map: P0=RS, P1=RW, P2=E, P3=BL, P4..P7=D4..D7
enum {
    PCF_RS = 0x01,
    PCF_E  = 0x04,
    PCF_BL = 0x08
};

// ATmega8 TWI master-transmitter status codes
enum {
    TWI_START       = 0x08,
    TWI_REP_START   = 0x10,
    TWI_MT_SLA_ACK  = 0x18,
    TWI_MT_DATA_ACK = 0x28
};

#define TWI_TIMEOUT_LOOPS 2000U

static uint8_t twi_wait_twint(void) {
    for (uint16_t i = 0; i < TWI_TIMEOUT_LOOPS; i++) {
        if (TWCR & (1 << TWINT)) {
            return 1;
        }
    }
    return 0;
}

static void twi_stop(void) {
    TWCR = (1 << TWINT) | (1 << TWSTO) | (1 << TWEN);
    for (uint16_t i = 0; i < TWI_TIMEOUT_LOOPS; i++) {
        if (!(TWCR & (1 << TWSTO))) {
            break;
        }
    }
}

static uint8_t pcf_write(uint8_t data) {
    TWCR = (1 << TWINT) | (1 << TWSTA) | (1 << TWEN);
    if (!twi_wait_twint()) {
        twi_stop();
        return 0;
    }
    uint8_t status = TWSR & 0xF8;
    if (status != TWI_START && status != TWI_REP_START) {
        twi_stop();
        return 0;
    }

    TWDR = (uint8_t)(LCD_I2C_ADDR << 1);
    TWCR = (1 << TWINT) | (1 << TWEN);
    if (!twi_wait_twint()) {
        twi_stop();
        return 0;
    }
    if ((TWSR & 0xF8) != TWI_MT_SLA_ACK) {
        twi_stop();
        return 0;
    }

    TWDR = data;
    TWCR = (1 << TWINT) | (1 << TWEN);
    if (!twi_wait_twint()) {
        twi_stop();
        return 0;
    }
    status = TWSR & 0xF8;
    twi_stop();
    return status == TWI_MT_DATA_ACK;
}

static uint8_t lcd_write_nibble(uint8_t nibble, uint8_t rs) {
    uint8_t base = (uint8_t)(PCF_BL |
                             (rs ? PCF_RS : 0) |
                             ((uint8_t)(nibble & 0x0F) << 4));
    if (!pcf_write((uint8_t)(base | PCF_E))) {
        return 0;
    }
    if (!pcf_write(base)) {
        return 0;
    }
    return 1;
}

static uint8_t lcd_write_byte(uint8_t value, uint8_t rs) {
    if (!lcd_write_nibble((uint8_t)(value >> 4), rs)) {
        return 0;
    }
    if (!lcd_write_nibble((uint8_t)(value & 0x0F), rs)) {
        return 0;
    }
    return 1;
}

void lcd_i2c_init(void) {
    TWBR = 32;  // 100 kHz @ 8 MHz with prescaler 1 (TWSR = 0)
    TWSR = 0;
    TWCR = (1 << TWEN);

    // Wait >40 ms for LCD power-up
    _delay_ms(20);
    _delay_ms(20);
    _delay_ms(20);

    // Backlight on, E low, RS/RW low
    if (!pcf_write(PCF_BL)) {
        return;
    }

    // HD44780 4-bit initialization sequence
    if (!lcd_write_nibble(0x03, 0)) { return; }
    _delay_ms(5);
    if (!lcd_write_nibble(0x03, 0)) { return; }
    _delay_ms(1);
    if (!lcd_write_nibble(0x03, 0)) { return; }
    _delay_ms(1);
    if (!lcd_write_nibble(0x02, 0)) { return; }
    _delay_ms(1);

    if (!lcd_write_byte(0x28, 0)) { return; }  // 4-bit, 2 lines, 5x8
    if (!lcd_write_byte(0x0C, 0)) { return; }  // display on, cursor off
    if (!lcd_write_byte(0x06, 0)) { return; }  // increment, no shift
    if (!lcd_write_byte(0x01, 0)) { return; }  // clear display
    _delay_ms(2);
}

void lcd_i2c_update(const SystemState *state) {
    if (state == 0) {
        return;
    }

    char line0[16];
    char line1[16];

    // Line 0: "M:POT D:FWD 075%"
    line0[0] = 'M';
    line0[1] = ':';
    if (state->mode == MODE_POT) {
        line0[2] = 'P'; line0[3] = 'O'; line0[4] = 'T';
    } else {
        line0[2] = 'B'; line0[3] = 'T'; line0[4] = 'N';
    }
    line0[5] = ' ';
    line0[6] = 'D';
    line0[7] = ':';
    if (state->fault) {
        line0[8] = 'F'; line0[9] = 'L'; line0[10] = 'T';
    } else if (state->dir == DIR_FWD) {
        line0[8] = 'F'; line0[9] = 'W'; line0[10] = 'D';
    } else if (state->dir == DIR_REV) {
        line0[8] = 'R'; line0[9] = 'E'; line0[10] = 'V';
    } else {
        line0[8] = 'S'; line0[9] = 'T'; line0[10] = 'P';
    }
    line0[11] = ' ';
    uint8_t duty = state->duty_pct;
    if (duty > 100) {
        duty = 100;
    }
    line0[12] = (char)('0' + (duty / 100));
    line0[13] = (char)('0' + ((duty / 10) % 10));
    line0[14] = (char)('0' + (duty % 10));
    line0[15] = '%';

    // Line 1: "SPD: +0125 RPM  "
    int32_t rpm = state->rpm;
    line1[0] = 'S'; line1[1] = 'P'; line1[2] = 'D'; line1[3] = ':'; line1[4] = ' ';
    line1[5] = (rpm < 0) ? '-' : '+';
    if (rpm < 0) {
        rpm = -rpm;
    }
    if (rpm > 9999) {
        rpm = 9999;
    }
    line1[6] = (char)('0' + ((rpm / 1000) % 10));
    line1[7] = (char)('0' + ((rpm / 100) % 10));
    line1[8] = (char)('0' + ((rpm / 10) % 10));
    line1[9] = (char)('0' + (rpm % 10));
    line1[10] = ' ';
    line1[11] = 'R';
    line1[12] = 'P';
    line1[13] = 'M';
    line1[14] = ' ';
    line1[15] = ' ';

    // Skip I2C traffic when the displayed text is unchanged
    static char prev0[16];
    static char prev1[16];
    static uint8_t have_prev = 0;
    if (have_prev) {
        uint8_t same = 1;
        for (uint8_t i = 0; i < 16; i++) {
            if (line0[i] != prev0[i] || line1[i] != prev1[i]) {
                same = 0;
                break;
            }
        }
        if (same) {
            return;
        }
    }

    if (!lcd_write_byte(0x80, 0)) { return; }
    for (uint8_t i = 0; i < 16; i++) {
        if (!lcd_write_byte((uint8_t)line0[i], 1)) { return; }
    }
    if (!lcd_write_byte(0xC0, 0)) { return; }
    for (uint8_t i = 0; i < 16; i++) {
        if (!lcd_write_byte((uint8_t)line1[i], 1)) { return; }
    }

    for (uint8_t i = 0; i < 16; i++) {
        prev0[i] = line0[i];
        prev1[i] = line1[i];
    }
    have_prev = 1;
}
