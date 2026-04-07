#include <Servo.h>
#include <Wire.h>

#define TRIG 9
#define ECHO 10
#define LED_ROJO 6
#define LED_VERDE 7
#define BUZZER 8
#define SERVO_COMPUERTA 3

Servo servoCompuerta;
const int direccionModulo3 = 3; // Envía directo al módulo 3

// Variables para control de detección
unsigned long ultimaDeteccion = 0;
const unsigned long TIEMPO_ESPERA = 3500; // Esperar 1.5s después de detectar

void setup() {
  Serial.begin(9600);
  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);
  pinMode(LED_ROJO, OUTPUT);
  pinMode(LED_VERDE, OUTPUT);
  pinMode(BUZZER, OUTPUT);

  Wire.begin();
  servoCompuerta.attach(SERVO_COMPUERTA);
  servoCompuerta.write(90);
  delay(1000);
  Serial.println("📏 Módulo 1 listo. Acerca caja y RETIRA LA MANO RÁPIDO");
}

void loop() {
  float altura = medirAltura();

  // Solo actuar si no ha habido detección reciente
  if (altura > 0.5 && (millis() - ultimaDeteccion > TIEMPO_ESPERA)) {
    ultimaDeteccion = millis();
    Serial.print("📦 Caja detectada. Altura: ");
    Serial.print(altura, 2);
    Serial.println(" cm");

    if (altura >= 6 && altura <= 9) { // Ajusta estos valores
      Serial.println("✅ Caja ACEPTADA");
      digitalWrite(LED_ROJO, LOW);
      digitalWrite(LED_VERDE, HIGH);
      tone(BUZZER, 500, 300);

      // Retardo antes de actuar (para que quites la mano)
      delay(800); 

      // Mover servo y activar banda
      servoCompuerta.write(45);
      delay(800);
      servoCompuerta.write(90);

      // Encender banda DIRECTAMENTE (sin pasar por módulo 2)
      Wire.beginTransmission(direccionModulo3);
      Wire.write('S'); // Encender
      Wire.endTransmission();
      Serial.println("🚀 Banda activada");

    } else {
      Serial.println("❌ Caja RECHAZADA");
      digitalWrite(LED_ROJO, HIGH);
      digitalWrite(LED_VERDE, LOW);
      tone(BUZZER, 1000, 500);
      servoCompuerta.write(135);
      delay(1000);
      servoCompuerta.write(90);
    }
  }
  delay(200);
}

float medirAltura() {
  digitalWrite(TRIG, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG, LOW);

  long duration = pulseIn(ECHO, HIGH, 30000);
  if (duration == 0) return 0;
  return 14.0 - (duration * 0.034 / 2);
}

  float distancia = duration * 0.034 / 2;
  return 14.0 - distancia;
}

