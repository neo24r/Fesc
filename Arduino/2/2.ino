#include <Wire.h>
#include <NewPing.h>


// Pines sensor ultrasónico
#define TRIG 7
#define ECHO 8
NewPing sensor(TRIG, ECHO, 30);


// Pines sensor de color
#define S0 4
#define S1 5
#define S2 6
#define S3 9
#define OUT 10


// Opcional: LEDS para etapas (puedes omitir)
#define LED_CAJA 11
#define LED_COLOR 12
#define LED_MOTOR 13


enum Estado {ESPERANDO_CAJA, ESPERANDO_COLOR, COLOR_LEIDO};
Estado estado = ESPERANDO_CAJA;


unsigned long tiempoInicio = 0;
const unsigned long TIEMPO_HASTA_COLOR = 3000;
const unsigned long TIEMPO_APAGADO = 5000;


void setup() {
  Serial.begin(9600);
  Wire.begin(); // Maestro


  pinMode(S0, OUTPUT); pinMode(S1, OUTPUT);
  pinMode(S2, OUTPUT); pinMode(S3, OUTPUT);
  pinMode(OUT, INPUT);
  digitalWrite(S0, HIGH); digitalWrite(S1, LOW);


  // LEDs de señalización (opcionales)
  pinMode(LED_CAJA, OUTPUT);
  pinMode(LED_COLOR, OUTPUT);
  pinMode(LED_MOTOR, OUTPUT);
  apagarTodosLEDs();


  Serial.println("📡 Módulo 2 inicializado. Esperando caja...");
}


void loop() {
  switch (estado) {
    case ESPERANDO_CAJA:
      if (sensor.ping_cm() > 0 && sensor.ping_cm() < 10) {
        Serial.println("📦 Caja detectada en sensor ultrasónico.");
        digitalWrite(LED_CAJA, HIGH);
        enviarComando('S');
        digitalWrite(LED_MOTOR, HIGH);
        tiempoInicio = millis();
        estado = ESPERANDO_COLOR;
      }
      break;


    case ESPERANDO_COLOR:
      if (millis() - tiempoInicio > TIEMPO_HASTA_COLOR) {
        char color = leerColor();
        enviarComando(color);
        digitalWrite(LED_COLOR, HIGH);
        tiempoInicio = millis();
        estado = COLOR_LEIDO;
      }
      break;


    case COLOR_LEIDO:
      if (millis() - tiempoInicio > TIEMPO_APAGADO) {
        enviarComando('P');
        digitalWrite(LED_MOTOR, LOW);
        digitalWrite(LED_CAJA, LOW);
        digitalWrite(LED_COLOR, LOW);
        Serial.println("🔁 Esperando nueva caja...");
        estado = ESPERANDO_CAJA;
      }
      break;
  }
}


char leerColor() {
  int rojo = medirColor(LOW, LOW);
  int verde = medirColor(HIGH, HIGH);
  int azul = medirColor(LOW, HIGH);


  Serial.println("🎨 Leyendo color...");
  Serial.print("🔴 Rojo: "); Serial.println(rojo);
  Serial.print("🟢 Verde: "); Serial.println(verde);
  Serial.print("🔵 Azul: "); Serial.println(azul);


  if (azul < rojo && azul < verde) {
    Serial.println("✅ Color detectado: Azul");
    return 'A';
  } else if (rojo < azul && rojo < verde) {
    Serial.println("✅ Color detectado: Rojo");
    return 'R';
  } else {
    Serial.println("⚠️ Color desconocido: Caja rechazada");
    return 'X';
  }
}


int medirColor(bool s2, bool s3) {
  digitalWrite(S2, s2);
  digitalWrite(S3, s3);
  delay(50);
  return pulseIn(OUT, LOW);
}


void enviarComando(char c) {
  Wire.beginTransmission(3);
  Wire.write(c);
  Wire.endTransmission();
  Serial.print("📤 Comando enviado al Módulo 3: ");
  Serial.println(c);
}


void apagarTodosLEDs() {
  digitalWrite(LED_CAJA, LOW);
  digitalWrite(LED_COLOR, LOW);
  digitalWrite(LED_MOTOR, LOW);
}


