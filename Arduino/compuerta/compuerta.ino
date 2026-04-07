#include <Servo.h>

Servo compuertaServo;  // Servomotor de la compuerta

int pinBuzzer = 8;     // Pin del buzzer
int pinLedVerde = 6;   // LED verde (Acceso permitido)
int pinLedRojo = 7;    // LED rojo (Acceso denegado)

int anguloCerrado = 10;   // Posición cerrada de la compuerta
int anguloAbierto = 100;  // Posición abierta de la compuerta
int tiempoEspera = 3000;  // 3 segundos de espera entre estados

void setup() {
    compuertaServo.attach(9);  // Conectar el servo al pin 9
    pinMode(pinBuzzer, OUTPUT);
    pinMode(pinLedVerde, OUTPUT);
    pinMode(pinLedRojo, OUTPUT);

    // Estado inicial: compuerta cerrada y LEDs apagados
    compuertaServo.write(anguloCerrado);
    digitalWrite(pinLedVerde, LOW);
    digitalWrite(pinLedRojo, LOW);
}

void loop() {
    // 🟢 Acceso permitido: LED verde encendido, buzzer suena, compuerta se abre
    digitalWrite(pinLedVerde, HIGH);
    digitalWrite(pinLedRojo, LOW);
    tone(pinBuzzer, 1000);  // Sonido del buzzer
    delay(500);  
    noTone(pinBuzzer);
    moverServoGradual(compuertaServo, anguloCerrado, anguloAbierto);
    delay(tiempoEspera);

    // ⚪ Estado neutral: LEDs apagados, compuerta cerrada
    digitalWrite(pinLedVerde, LOW);
    digitalWrite(pinLedRojo, LOW);
    moverServoGradual(compuertaServo, anguloAbierto, anguloCerrado);
    delay(tiempoEspera);

    // 🔴 Acceso denegado: LED rojo encendido, buzzer suena, compuerta no se abre
    digitalWrite(pinLedVerde, LOW);
    digitalWrite(pinLedRojo, HIGH);
    tone(pinBuzzer, 500);  // Sonido del buzzer (tono más bajo)
    delay(500);  
    noTone(pinBuzzer);
    delay(tiempoEspera);
}

// Función para mover el servo suavemente
void moverServoGradual(Servo servo, int inicio, int fin) {
    int paso = (inicio < fin) ? 1 : -1;
    for (int pos = inicio; pos != fin; pos += paso) {
        servo.write(pos);
        delay(15);  // Ajustar para suavidad
    }
    servo.write(fin);
}
