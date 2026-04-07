#include <Wire.h>
#include <Servo.h>

#define IN1 2
#define IN2 3
#define ENA 9
#define SERVO_PIN 6

Servo rampa;

void setup() {
  Serial.begin(9600);
  Wire.begin(3);
  Wire.onReceive(recibirDatos);

  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(ENA, OUTPUT);
  
  rampa.attach(SERVO_PIN);
  rampa.write(90);
  detenerMotor();
  Serial.println("⚙️ Módulo 3 listo");
}

void loop() {
  delay(1000); // No necesita hacer nada en el loop
}

void recibirDatos(int cantidad) {
  while (Wire.available()) {
    char comando = Wire.read();
    Serial.print("📥 Recibido: ");
    Serial.println(comando);

    switch(comando) {
      case 'S': 
        iniciarMotor();
        break;
      case 'P': 
        detenerMotor();
        break;
      case 'R': 
        moverRampa(30, "🔴 Rojo → 30°");
        break;
      case 'A': 
        moverRampa(150, "🔵 Azul → 150°");
        break;
      case 'X': 
        moverRampa(90, "⚫ Neutral → 90°");
        break;
    }
  }
}

void iniciarMotor() {
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  analogWrite(ENA, 200); // Velocidad media
  Serial.println("🚂 Banda encendida");
}

void detenerMotor() {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  analogWrite(ENA, 0);
  Serial.println("🛑 Banda detenida");
}

void moverRampa(int angulo, String mensaje) {
  Serial.println(mensaje);
  rampa.write(angulo);
  delay(1000);
  rampa.write(90);
}
