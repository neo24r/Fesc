/*EJEMPLO DE PRACTICA No. 6 Servomotor*/

#include <Servo.h>
Servo myservo; //Crear el objeto servo para controlar un servo
//Doce objetos servo se pueden crear en la mayoría de las placas
int pos = 0; //Variable para almacenar la posición del servo

void setup() {
  myservo.attach(9);//Conecta el servo al pin 9
}

void loop() {
  for (pos = 0; pos <= 180; pos ++) {//Va de 0° a 180° en pasos de 1 grado
    myservo.write(pos);//Servo va a la posición de la variable "pos"
    delay(15);//Espera 15ms para que el Servo alcance la posición
}
  for (pos = 180; pos >= 0; pos --) {
    myservo.write(pos);
    delay(15);
  }
}