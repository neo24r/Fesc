#include <Wire.h>
#include <NewPing.h>

// Pines sensor ultrasónico
#define TRIG 7
#define ECHO 8
NewPing sensor(TRIG, ECHO, 30);

// LEDs para señalización (opcional)
#define LED_CAJA 11
#define LED_COLOR 12
#define LED_MOTOR 13

enum Estado {ESPERANDO_CAJA, ESPERANDO_COLOR, COLOR_LEIDO};
Estado estado = ESPERANDO_CAJA;

unsigned long tiempoInicio = 0;
const unsigned long TIEMPO_HASTA_COLOR = 3000; // Espera 3 segundos para "leer" el color
const unsigned long TIEMPO_APAGADO = 5000;     // Tiempo de espera después de clasificar

void setup() {
  Serial.begin(9600);
  Wire.begin(); // Inicia comunicación I2C como maestro

  // Configura LEDs (opcional)
  pinMode(LED_CAJA, OUTPUT);
  pinMode(LED_COLOR, OUTPUT);
  pinMode(LED_MOTOR, OUTPUT);
  apagarTodosLEDs();

  Serial.println("📡 Módulo 2 inicializado (SIMULACIÓN AZUL). Esperando caja...");
}

void loop() {
  switch (estado) {
    case ESPERANDO_CAJA:
      if (sensor.ping_cm() > 0 && sensor.ping_cm() < 10) {
        Serial.println("📦 Caja detectada en sensor ultrasónico.");
        digitalWrite(LED_CAJA, HIGH);
        enviarComando('S'); // Enciende la banda en Módulo 3
        digitalWrite(LED_MOTOR, HIGH);
        tiempoInicio = millis();
        estado = ESPERANDO_COLOR;
      }
      break;

    case ESPERANDO_COLOR:
      if (millis() - tiempoInicio > TIEMPO_HASTA_COLOR) {
        // SIMULACIÓN: Envía 'A' (azul) directamente sin usar sensor de color
        enviarComando('A'); 
        digitalWrite(LED_COLOR, HIGH);
        Serial.println("🎨 SIMULACIÓN: Color detectado → 🔵 Azul");
        tiempoInicio = millis();
        estado = COLOR_LEIDO;
      }
      break;

    case COLOR_LEIDO:
      if (millis() - tiempoInicio > TIEMPO_APAGADO) {
        enviarComando('P'); // Apaga la banda en Módulo 3
        apagarTodosLEDs();
        Serial.println("🔁 Esperando nueva caja...");
        estado = ESPERANDO_CAJA;
      }
      break;
  }
}

// Función simplificada para simular siempre azul
char leerColor() {
  return 'A'; // Fuerza el envío de 'A' (azul)
}

void enviarComando(char c) {
  Wire.beginTransmission(3); // Dirección del Módulo 3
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