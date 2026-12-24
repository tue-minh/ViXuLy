#pragma once
#include <stdint.h>
#include "config.h"

// Timer1 PWM, ~FAULT input, INT0 encoder and ADC0 pot reader.
void    motor_init(void);
void    motor_drive(int8_t signed_pct);     // -100..+100; >0 = IN1 PWM, <0 = IN2 PWM, 0 = coast
uint8_t motor_fault_active(void);           // 1 while DRV8872 ~FAULT pin is LOW
int16_t motor_rpm_sample(void);             // call every ENCODER_SAMPLE_MS; returns signed RPM
uint8_t pot_read_pct(void);                 // smoothed pot, 0..100 (small dead band at the bottom)
