#include <Servo.h>

// Definición de pines
const int trigPin = 9;
const int echoPin = 10;
const int servo1Pin = 5;  // Servo que empuja hacia adelante (pin 5)
const int servo2Pin = 3;  // Servo que empuja hacia atrás (pin 3)
const int ledVerde = 7;   // LED verde (pin 7)
const int ledRojo = 8;    // LED rojo (pin 8)
const int buzzer = 4;     // Buzzer (pin 4)

Servo servo1, servo2;

long duration;
int distance;

// Tamaño límite para cajas
const int maxCaja = 10;  // Tamaño máximo permitido (10 cm)

// Distancia mínima para detectar la caja
const int distanciaMinima = 14;

void setup() {
  Serial.begin(9600);

  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  pinMode(ledVerde, OUTPUT);
  pinMode(ledRojo, OUTPUT);
  pinMode(buzzer, OUTPUT);

  servo1.attach(servo1Pin);  // Servo en pin 5 (hacia adelante)
  servo2.attach(servo2Pin);  // Servo en pin 3 (hacia atrás)

  // Posicionar servos en 5° (posición inicial)
  servo1.write(5);
  servo2.write(5);
}

void loop() {
  int tamanoCaja = medirCaja();  // Medir el tamaño de la caja

  // Solo actuar si la distancia detectada está dentro del rango
  if (tamanoCaja > 0 && tamanoCaja <= distanciaMinima) {
    delay(2000);  // Esperar 2 segundos antes de actuar
    evaluarCaja(tamanoCaja);
  } else {
    // Si no se detecta nada, simplemente sigue funcionando
    Serial.println("Esperando caja...");
  }

  delay(500);  // Esperar 0.5 segundos antes de la siguiente medición
}

// Función para medir la distancia con el sensor ultrasónico
int medirCaja() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  duration = pulseIn(echoPin, HIGH);
  int distancia = duration * 0.034 / 2; // Convertir tiempo en cm

  Serial.print("Distancia detectada: ");
  Serial.print(distancia);
  Serial.println(" cm");

  return distancia;  // Regresar la distancia medida
}

// Función para evaluar el tamaño de la caja y actuar
void evaluarCaja(int tamanoCaja) {
  Serial.print("Tamaño de caja: ");
  Serial.println(tamanoCaja);

  if (tamanoCaja < maxCaja) {
    aceptarCaja();   // Si la caja es menor que el tamaño máximo, aceptarla (mover hacia adelante)
  } else {
    rechazarCaja();  // Si es más grande, rechazarla (mover hacia atrás)
  }

  // Regresar servos a 5° tras empujar
  delay(1000);
  servo1.write(5);
  servo2.write(5);
}

// Función para empujar la caja hacia adelante (aceptar)
void aceptarCaja() {
  Serial.println("Caja aceptada.");
  digitalWrite(ledRojo, HIGH);   // Encender LED rojo al aceptar (invertido)
  tone(buzzer, 500, 200);  // Sonido de aceptación (invertido)

  servo1.write(90);  // Empujar hacia adelante
  delay(1000);
  servo1.write(5);

  digitalWrite(ledRojo, LOW);  // Apagar LED rojo
}

// Función para empujar la caja hacia atrás (rechazar)
void rechazarCaja() {
  Serial.println("Caja rechazada.");
  digitalWrite(ledVerde, HIGH);  // Encender LED verde al rechazar (invertido)
  tone(buzzer, 1000, 200);  // Sonido de rechazo (invertido)

  servo2.write(90);  // Empujar hacia atrás
  delay(1000);
  servo2.write(5);

  digitalWrite(ledVerde, LOW);  // Apagar LED verde
}



