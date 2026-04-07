/*EJEMPLO DE PRACTICA No. 7 Buzzer*/

#define BUZZER 9//Asigna un pin al buzzer
int notes[] = { 524, 588, 660, 699, 785, 881, 989 };//Notas DO, RE, MI, FA, SOL, LA y SI

void setup(){
  pinMode(BUZZER, OUTPUT);
}

void loop(){
  //Reproduce la escala musical de 7 notas
  for (int i = 0; i < 7; i++){
    tone(BUZZER, notes[i], 1000);// Lanza señal en Hz por el pin 9 durante 1 segundo
    delay(1000);
  }

  delay(1000);
}