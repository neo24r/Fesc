int puls1 = 2;    // Primer botón (Pin 2)
int puls2 = 3;    // Segundo botón (Pin 3)
int puls3 = 4;    // Tercer botón (Pin 4)
int puls4 = 5;    // Cuarto botón (Pin 5)
int puls5 = 6;    // Quinto botón (Pin 6)
int puls6 = 7;    // Sexto botón (Pin 7)
int puls7 = 8;    // Séptimo botón (Pin 8)
int buzz = 9;     // Pin del buzzer
int notaDo = 524; // Nota DO (frecuencia 524 Hz)
int notaRe = 587; // Nota RE (frecuencia 587 Hz)
int notaMi = 659; // Nota MI (frecuencia 659 Hz)
int notaFa = 698; // Nota FA (frecuencia 698 Hz)
int notaSol = 784; // Nota SOL (frecuencia 784 Hz)
int notaLa = 880;  // Nota LA (frecuencia 880 Hz)
int notaSi = 988;  // Nota SI (frecuencia 988 Hz)

void setup(){
  pinMode(buzz, OUTPUT);  // Pin del buzzer como salida
  pinMode(puls1, INPUT);  // Primer botón como entrada
  pinMode(puls2, INPUT);  // Segundo botón como entrada
  pinMode(puls3, INPUT);  // Tercer botón como entrada
  pinMode(puls4, INPUT);  // Cuarto botón como entrada
  pinMode(puls5, INPUT);  // Quinto botón como entrada
  pinMode(puls6, INPUT);  // Sexto botón como entrada
  pinMode(puls7, INPUT);  // Séptimo botón como entrada
}

void loop(){
  // Si el botón 1 está presionado, toca la nota DO
  if(digitalRead(puls1) == HIGH){ 
    tone(buzz, notaDo);
  } 
  // Si el botón 2 está presionado, toca la nota RE
  else if(digitalRead(puls2) == HIGH){ 
    tone(buzz, notaRe);
  }
  // Si el botón 3 está presionado, toca la nota MI
  else if(digitalRead(puls3) == HIGH){ 
    tone(buzz, notaMi);
  }
  // Si el botón 4 está presionado, toca la nota FA
  else if(digitalRead(puls4) == HIGH){ 
    tone(buzz, notaFa);
  }
  // Si el botón 5 está presionado, toca la nota SOL
  else if(digitalRead(puls5) == HIGH){ 
    tone(buzz, notaSol);
  }
  // Si el botón 6 está presionado, toca la nota LA
  else if(digitalRead(puls6) == HIGH){ 
    tone(buzz, notaLa);
  }
  // Si el botón 7 está presionado, toca la nota SI
  else if(digitalRead(puls7) == HIGH){ 
    tone(buzz, notaSi);
  }
  else {
    noTone(buzz);  // Detener el sonido si ninguno de los botones está presionado
  }
}


