/*EJEMPLO DE PRACTICA No. 10 Piano en Arduino*/
int puls = 2;
int buzz = 9;
int notaDo = 524;

void setup(){

  pinMode(buzz, OUTPUT);
  pinMode(puls, INPUT);
}

void loop(){

  if(digitalRead(puls) == 1){//En lugar de 1 se puede utilizar HIGH
    tone(buzz, notaDo);
  }else{
    noTone(buzz);
  }
}