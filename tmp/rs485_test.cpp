// Temporary node link test: no ADC, timer sampling, or sensor processing.
// Blue Pill: PA9 -> module RXD/DI; PA10 <- module TXD/RO; PB0 -> EN.
#include <Arduino.h>

HardwareSerial rs485(PA10, PA9);
uint32_t sequence = 0;

void setup() {
  pinMode(PC13, OUTPUT);
  digitalWrite(PC13, HIGH);
  pinMode(PB0, OUTPUT);
  digitalWrite(PB0, LOW);
  rs485.begin(115200, SERIAL_8N1);
  delay(200);
}

void loop() {
  digitalWrite(PC13, LOW); // Typical Blue Pill user LED is active low.
  digitalWrite(PB0, HIGH);
  delayMicroseconds(100);
  rs485.print("NODE_RS485_TEST seq=");
  rs485.println(++sequence);
  rs485.flush();
  delayMicroseconds(100);
  digitalWrite(PB0, LOW);
  delay(100);
  digitalWrite(PC13, HIGH);
  delay(900);
}
