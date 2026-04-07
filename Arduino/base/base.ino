#include <Servo.h>

Servo baseServo;  // Servomotor que gira la base

int anguloIzquierda = 5;   // Giro a la izquierda
int anguloCentro = 90;   // Posición central
int anguloDerecha = 175;   // Giro a la derecha
int tiempoEspera = 3000;  // 3 segundos entre movimientos

void setup() {
    baseServo.attach(9);  // Conectar el servo al pin 9
    baseServo.write(anguloCentro);  // Iniciar en 90°
    delay(tiempoEspera);
}

void loop() {
    // Mover a 5°
    moverServoGradual(baseServo, anguloCentro, anguloIzquierda);
    delay(tiempoEspera);  

    // Mover a 175°
    moverServoGradual(baseServo, anguloIzquierda, anguloDerecha);
    delay(tiempoEspera);

    // Regresar a 90°
    moverServoGradual(baseServo, anguloDerecha, anguloCentro);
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
