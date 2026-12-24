#include "uart_cli.h"
#include <avr/io.h>
#include <avr/pgmspace.h>

enum {
    UART_LINE_MAX = 24
};

static char    s_line[UART_LINE_MAX];
static uint8_t s_line_len = 0;
static uint8_t s_line_overflow = 0;

static void uart_tx_byte(char c) {
    while (!(UCSRA & (1 << UDRE))) {
    }
    UDR = (uint8_t)c;
}

static void uart_tx_str(const char *s) {
    while (*s) {
        uart_tx_byte(*s++);
    }
}

static void uart_tx_pgm(PGM_P s) {
    char c;
    while ((c = (char)pgm_read_byte(s++)) != 0) {
        uart_tx_byte(c);
    }
}

static void uart_tx_uint16(uint16_t value) {
    char buf[5];
    uint8_t n = 0;
    do {
        buf[n++] = (char)('0' + (value % 10));
        value /= 10;
    } while (value != 0);
    while (n > 0) {
        uart_tx_byte(buf[--n]);
    }
}

static void uart_tx_int16(int16_t value) {
    if (value < 0) {
        uart_tx_byte('-');
        uart_tx_uint16((uint16_t)(-(int32_t)value));
    } else {
        uart_tx_uint16((uint16_t)value);
    }
}

static uint8_t uart_parse_line(const char *s, UartCmd *cmd) {
    while (*s == ' ' || *s == '\t') {
        s++;
    }
    if (*s == '\0') {
        return 0;
    }
    char c = *s++;
    if (c >= 'a' && c <= 'z') {
        c = (char)(c - ('a' - 'A'));
    }

    cmd->value = 0;

    switch (c) {
        case 'F':
            cmd->type = CMD_FWD;
            return 1;
        case 'B':
            cmd->type = CMD_BACK;
            return 1;
        case 'S':
            cmd->type = CMD_STOP;
            return 1;
        case 'M':
            cmd->type = CMD_TOGGLE_MODE;
            return 1;
        case 'L':
            cmd->type = CMD_TOGGLE_LOG;
            return 1;
        case 'C':
            cmd->type = CMD_CLEAR_FAULT;
            return 1;
        case 'H':
        case '?':
            cmd->type = CMD_HELP;
            return 1;
        case 'V': {
            while (*s == ' ' || *s == '\t') {
                s++;
            }
            int8_t sign = 1;
            if (*s == '-') {
                sign = -1;
                s++;
            } else if (*s == '+') {
                s++;
            }
            if (*s < '0' || *s > '9') {
                return 0;
            }
            int16_t value = 0;
            while (*s >= '0' && *s <= '9') {
                if (value < 100) {
                    value = (int16_t)(value * 10 + (*s - '0'));
                    if (value > 100) {
                        value = 100;
                    }
                }
                s++;
            }
            value = (int16_t)(value * sign);
            cmd->type = CMD_SET_SPEED;
            cmd->value = (int8_t)value;
            return 1;
        }
        default:
            break;
    }
    return 0;
}

void uart_init(void) {
    UBRRH = 0;   // URSEL = 0 selects UBRRH
    UBRRL = 51;  // 9600 bps @ 8 MHz, U2X = 0
    UCSRB = (1 << RXEN) | (1 << TXEN);
    UCSRC = (1 << URSEL) | (1 << UCSZ1) | (1 << UCSZ0);  // 8N1
}

uint8_t uart_poll_cmd(UartCmd *out_cmd) {
    if (out_cmd == 0) {
        return 0;
    }

    while (UCSRA & (1 << RXC)) {
        char c = (char)UDR;
        if (c == '\r' || c == '\n') {
            uint8_t parsed = 0;
            if (!s_line_overflow && s_line_len > 0) {
                s_line[s_line_len] = '\0';
                parsed = uart_parse_line(s_line, out_cmd);
            }
            s_line_len = 0;
            s_line_overflow = 0;
            if (parsed) {
                return 1;
            }
        } else if (s_line_len < (UART_LINE_MAX - 1)) {
            s_line[s_line_len++] = c;
        } else {
            s_line_overflow = 1;
        }
    }
    return 0;
}

void uart_log_state(const SystemState *state) {
    if (state == 0) {
        return;
    }

    uart_tx_pgm(PSTR("MODE="));
    if (state->mode == MODE_POT) {
        uart_tx_pgm(PSTR("POT"));
    } else {
        uart_tx_pgm(PSTR("BTN"));
    }

    uart_tx_pgm(PSTR(" DIR="));
    if (state->dir == DIR_FWD) {
        uart_tx_pgm(PSTR("FWD"));
    } else if (state->dir == DIR_REV) {
        uart_tx_pgm(PSTR("REV"));
    } else {
        uart_tx_pgm(PSTR("STP"));
    }

    uart_tx_pgm(PSTR(" PWM="));
    uint8_t duty = state->duty_pct;
    if (duty > 100) {
        duty = 100;
    }
    uart_tx_uint16((uint16_t)duty);
    uart_tx_byte('%');

    uart_tx_pgm(PSTR(" RPM="));
    uart_tx_int16(state->rpm);

    uart_tx_pgm(PSTR(" FLT="));
    uart_tx_byte(state->fault ? '1' : '0');

    uart_tx_pgm(PSTR("\r\n"));
}

static const char s_help[] PROGMEM =
    "Commands:\r\n"
    "  F        Run forward\r\n"
    "  B        Run backward\r\n"
    "  S        Stop\r\n"
    "  M        Toggle mode (POT/BTN)\r\n"
    "  V <n>    Set speed -100..100\r\n"
    "  L        Toggle periodic log\r\n"
    "  C        Clear fault\r\n"
    "  H or ?   Show this help\r\n";

void uart_print_help(void) {
    uart_tx_pgm(s_help);
}

void uart_print_event(const char *msg) {
    if (msg != 0) {
        uart_tx_str(msg);
    }
    uart_tx_pgm(PSTR("\r\n"));
}
