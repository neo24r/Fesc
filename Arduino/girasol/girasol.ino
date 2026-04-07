#include <Servo.h>

Servo servo;  // Servo motor
int ldrIzq = A0;  // Fotoresistencia izquierda
int ldrDer = A1;  // Fotoresistencia derecha

int valorIzq, valorDer;
int angulo = 90;  // Posición inicial centrada

void setup() {
  servo.attach(9);  // Conectar el servo al pin 9
  pinMode(ldrIzq, INPUT);
  pinMode(ldrDer, INPUT);

  servo.write(angulo);  // Posicionar el servo en el centro al inicio
}

void loop() {
  // Leer los valores de las fotoresistencias
  valorIzq = analogRead(ldrIzq);
  valorDer = analogRead(ldrDer);

  // Comparar valores y mover el servo
  if (valorIzq > valorDer + 50) { 
    angulo += 2;  // Mueve el servo a la izquierda
  } else if (valorDer > valorIzq + 50) { 
    angulo -= 2;  // Mueve el servo a la derecha
  }

  // Limitar el ángulo entre 0° y 180°
  angulo = constrain(angulo, 3, 175);

  // Mover el servo
  servo.write(angulo);
  delay(15);  // Pequeña pausa para estabilidad
}
