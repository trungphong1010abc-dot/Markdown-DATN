// Standalone gateway link test. Disconnect the STM32 node from the RS485 bus.
// ESP32 GPIO17 -> module RXD/DI; GPIO16 <- module TXD/RO.
// MAX13487E module handles direction; no EN GPIO is used.
#include <Arduino.h>

HardwareSerial rs485(2);
uint32_t sequence = 0;

void setup() {
  Serial.begin(115200);
  rs485.begin(115200, SERIAL_8N1, 16, 17);
  delay(300);
  Serial.println("GATEWAY TEST READY: GPIO17 TX, GPIO16 RX, 115200 8N1");
}

void loop() {
  char message[64];
  snprintf(message, sizeof(message), "GATEWAY_RS485_TEST seq=%lu", (unsigned long)++sequence);
  rs485.println(message);
  rs485.flush();
  Serial.println(message); // Local USB status; the adapter must receive its own copy via A/B.
  delay(1000);
}
