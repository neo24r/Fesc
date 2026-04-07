#include <Servo.h>

// Pines del sensor de color TCS3200
#define S0 2
#define S1 3
#define S2 4
#define S3 5
#define OUT 6

// Pin del servomotor
#define SERVO_PIN 10

Servo myservo;

void setup() {
  Serial.begin(9600);
  
  // Configuración del sensor de color
  pinMode(S0, OUTPUT);
  pinMode(S1, OUTPUT);
  pinMode(S2, OUTPUT);
  pinMode(S3, OUTPUT);
  pinMode(OUT, INPUT);
  
  // Escalado de frecuencia al 20% (puedes ajustarlo)
  digitalWrite(S0, HIGH);
  digitalWrite(S1, LOW);
  
  myservo.attach(SERVO_PIN);
  myservo.write(90); // Posición inicial
}

void loop() {
  int red, green, blue;
  
  // Leer componente roja
  digitalWrite(S2, LOW);
  digitalWrite(S3, LOW);
  red = pulseIn(OUT, LOW);
  
  // Leer componente verde
  digitalWrite(S2, HIGH);
  digitalWrite(S3, HIGH);
  green = pulseIn(OUT, LOW);
  
  // Leer componente azul
  digitalWrite(S2, LOW);
  digitalWrite(S3, HIGH);
  blue = pulseIn(OUT, LOW);
  
  // Mostrar valores en el monitor serial (para depuración)
  Serial.print("R: ");
  Serial.print(red);
  Serial.print(" | G: ");
  Serial.print(green);
  Serial.print(" | B: ");
  Serial.println(blue);
  
  // Determinar el color predominante
  if (red < blue && red < green && red < 100) { // Si el rojo es bajo (ajustar umbral)
    Serial.println("Color ROJO detectado");
    myservo.write(160); // Mover a 160°
  } 
  else if (blue < red && blue < green && blue < 100) { // Si el azul es bajo (ajustar umbral)
    Serial.println("Color AZUL detectado");
    myservo.write(30); // Mover a 30°
  } 
  else {
    Serial.println("Color desconocido o ninguno");
    myservo.write(90); // Mover a 90° (posición neutra)
  }
  
  delay(500); // Pequeña pausa para estabilidad
}