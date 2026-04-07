#include <Servo.h>

Servo myservo; 
int ldrPin = A0; 
int valorLDR; 
int angulo; 

void setup() {
  myservo.attach(8); // Conectar el servo al pin 9
  delay(20);
  pinMode(ldrPin, INPUT); 
}

void loop() {
  valorLDR = analogRead(ldrPin); 
  angulo = map(valorLDR, 5, 250, 3, 175);
  myservo.write(angulo); 
  delay(0); 
}
