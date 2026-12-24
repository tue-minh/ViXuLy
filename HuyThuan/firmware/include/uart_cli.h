#pragma once
#include <stdint.h>
#include "config.h"

void    uart_init(void);
uint8_t uart_poll_cmd(UartCmd *out_cmd);
void    uart_log_state(const SystemState *state);
void    uart_print_help(void);
void    uart_print_event(const char *msg);
