#include <Servo.h>

// Definir pines del sensor ultrasónico
#define TRIG 9
#define ECHO 10

// Definir pines de los LEDs y Buzzer
#define LED_ROJO 6
#define LED_VERDE 7
#define BUZZER 8

// Crear objetos servo
Servo servoBase;
Servo servoCompuerta;

// Definir pines de servos
#define SERVO_BASE 3       // Base en el pin 3
#define SERVO_COMPUERTA 5  // Compuerta en el pin 5

void setup() {
    Serial.begin(9600);
    pinMode(TRIG, OUTPUT);
    pinMode(ECHO, INPUT);
    pinMode(LED_ROJO, OUTPUT);
    pinMode(LED_VERDE, OUTPUT);
    pinMode(BUZZER, OUTPUT);

    servoBase.attach(SERVO_BASE);
    servoCompuerta.attach(SERVO_COMPUERTA);

    // Posiciones iniciales
    servoBase.write(10);        // Base en posición inicial
    servoCompuerta.write(90);   // Compuerta cerrada
}

void loop() {
    float altura = medirAltura();

    // Solo activarse si la caja está presente (altura detectada)
    if (altura > 0 && altura < 12) {
        Serial.print("Altura detectada: ");
        Serial.println(altura);

        if (altura < 3 || altura > 8) {  // Nueva condición (antes 10 cm, ahora 8 cm)
            // Caja rechazada
            digitalWrite(LED_ROJO, HIGH);
            digitalWrite(LED_VERDE, LOW);
            tone(BUZZER, 1000);  // Sonido de advertencia (tono alto)
            delay(500);
            noTone(BUZZER);

        } else {
            // Caja aceptada
            digitalWrite(LED_ROJO, LOW);
            digitalWrite(LED_VERDE, HIGH);
            tone(BUZZER, 500);  // Sonido de confirmación (tono más bajo)
            delay(300);
            noTone(BUZZER);

            // 🔹 Primero abrir la compuerta
            servoCompuerta.write(170);
            delay(1000);

            // 🔹 Luego levantar la base para empujar la caja
            servoBase.write(100);
            delay(1000);
            servoBase.write(10);  // Volver a la posición inicial

            // 🔹 Cerrar la compuerta después de tirar la caja
            servoCompuerta.write(90);
        }

        // Asegurar que después de la operación, los servos vuelvan a su estado inicial
        servoBase.write(10);
        servoCompuerta.write(90);

        delay(2000);  // Pequeña pausa antes de medir otra caja
    } else {
        // Si no hay caja, mantener los LEDs apagados y servos en posición inicial
        digitalWrite(LED_ROJO, LOW);
        digitalWrite(LED_VERDE, LOW);
        servoBase.write(10);
        servoCompuerta.write(90);
    }

    delay(500);  // Pequeña espera antes de volver a medir
}

// Función para medir la altura de la caja
float medirAltura() {
    digitalWrite(TRIG, LOW);
    delayMicroseconds(2);
    digitalWrite(TRIG, HIGH);
    delayMicroseconds(10);
    digitalWrite(TRIG, LOW);

    long duration = pulseIn(ECHO, HIGH, 30000);  // Máximo 30 ms para evitar errores
    if (duration == 0) return -1;  // Si no detecta nada, retorna -1

    float distance = duration * 0.034 / 2;

    // Convertir distancia en altura relativa (máximo 12 cm)
    return 12 - distance;
}

