#include <Arduino.h>
#include "config.h"
#include "motor_control.h"

#define POT_DEADBAND_PCT 2

static volatile int16_t enc_ticks;
static uint16_t pot_acc;    // EMA accumulator, scaled by 2^POT_SMOOTH_SHIFT

// Encoder: channel A rising edge on INT0, channel B level gives direction.
ISR(INT0_vect)
{
#if ENCODER_INVERT_DIR
    if (PIND & (1 << ENC_B_PIN)) enc_ticks++; else enc_ticks--;
#else
    if (PIND & (1 << ENC_B_PIN)) enc_ticks--; else enc_ticks++;
#endif
}

static uint16_t adc_read(void)
{
    ADCSRA |= (1 << ADSC);
    while (ADCSRA & (1 << ADSC)) { }
    return ADC;
}

void motor_init(void)
{
    // H-bridge inputs: outputs, low (coast)
    PORTB &= ~((1 << MOTOR_IN1_PIN) | (1 << MOTOR_IN2_PIN));
    DDRB  |=  (1 << MOTOR_IN1_PIN) | (1 << MOTOR_IN2_PIN);

    // Timer1: 8-bit Fast PWM (WGM12:0 = 5), clk/1 => 8 MHz / 256 = 31.25 kHz.
    // OC1A/OC1B stay disconnected until motor_drive() enables one of them.
    TCCR1A = (1 << WGM10);
    TCCR1B = (1 << WGM12) | (1 << CS10);
    OCR1A = 0;
    OCR1B = 0;

    // ENC_A, ENC_B, ~FAULT: plain inputs, external pull-ups on the board
    DDRD  &= ~((1 << ENC_A_PIN) | (1 << ENC_B_PIN) | (1 << MOTOR_FAULT_PIN));
    PORTD &= ~((1 << ENC_A_PIN) | (1 << ENC_B_PIN) | (1 << MOTOR_FAULT_PIN));

    // INT0 on rising edge (ATmega8: MCUCR / GICR)
    MCUCR |= (1 << ISC01) | (1 << ISC00);
    GICR  |= (1 << INT0);

    // ADC0: AVcc reference, clk/128 = 62.5 kHz
    DDRC  &= ~(1 << POT_ADC_CH);
    PORTC &= ~(1 << POT_ADC_CH);
    ADMUX  = (1 << REFS0) | POT_ADC_CH;
    ADCSRA = (1 << ADEN) | (1 << ADPS2) | (1 << ADPS1) | (1 << ADPS0);
    pot_acc = adc_read() << POT_SMOOTH_SHIFT;
}

void motor_drive(int8_t signed_pct)
{
    uint8_t duty = signed_pct < 0 ? -signed_pct : signed_pct;
    if (duty > 100) duty = 100;
    uint8_t ocr = (uint16_t)duty * 255 / 100;

    if (duty == 0) {
        TCCR1A = (1 << WGM10);
        PORTB &= ~((1 << MOTOR_IN1_PIN) | (1 << MOTOR_IN2_PIN));
    } else if (signed_pct > 0) {
        PORTB &= ~(1 << MOTOR_IN2_PIN);
        OCR1A = ocr;
        TCCR1A = (1 << WGM10) | (1 << COM1A1);
    } else {
        PORTB &= ~(1 << MOTOR_IN1_PIN);
        OCR1B = ocr;
        TCCR1A = (1 << WGM10) | (1 << COM1B1);
    }
}

uint8_t motor_fault_active(void)
{
    return !(PIND & (1 << MOTOR_FAULT_PIN));
}

int16_t motor_rpm_sample(void)
{
    uint8_t sreg = SREG;
    cli();
    int16_t ticks = enc_ticks;
    enc_ticks = 0;
    SREG = sreg;

    // rpm = ticks / PPR * (60000 / ENCODER_SAMPLE_MS)
    return (int16_t)((int32_t)ticks * 60000L / (ENCODER_PPR * (int32_t)ENCODER_SAMPLE_MS));
}

uint8_t pot_read_pct(void)
{
    pot_acc = pot_acc - (pot_acc >> POT_SMOOTH_SHIFT) + adc_read();
    uint16_t adc = pot_acc >> POT_SMOOTH_SHIFT;

    uint8_t pct = (uint32_t)adc * 100 / 1023;
    return pct <= POT_DEADBAND_PCT ? 0 : pct;
}
