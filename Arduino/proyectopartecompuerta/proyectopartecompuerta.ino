#include <Servo.h>

// Definir servos y pines
Servo servo1;
Servo servo2;
const int servo1Pin = 9;  // Primer servo
const int servo2Pin = 10; // Segundo servo

void setup() {
  servo1.attach(servo1Pin);
  servo2.attach(servo2Pin);

  servo1.write(90);  // Posición 90°
  servo2.write(90);  // Posición 90°
}

void loop() {
  // No se hace nada en el loop, los servos permanecen en 90°
}
