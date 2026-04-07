void setup() {
  pinMode(A5, INPUT); // Asigna A5 como entrada
  Serial.begin(9600); // Inicia la comunicación serie
}

void loop() {
  int entradaSensor = analogRead(A5); // Lee el valor del sensor en A5
  
  Serial.print("Entrada LDR = ");
  Serial.println(entradaSensor); // Imprime el valor y salta de línea

  delay(1000); // Espera 1 segundo entre lecturas
}
