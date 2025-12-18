# Calculadora média escolar
# Arredondar duas casas
nota1 = 7.5;
nota2 = 8.0;
nota3 = 6.5;

def calcMedio(a, b, c):
  res = a + b + c;
  media = res / 3;
  return media;


resMedia = calcMedio(nota1, nota2, nota3);
resArr = round(resMedia, 2);
print(f"Nota 1: {nota1}\nNota 2: {nota2}\nNota 3: {nota3}\nMédia: {resArr}");
