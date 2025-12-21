print("----------------Calculadora IMC -----------------")
peso = float(input("Digite o seu peso (kg): "));
altura = float(input("Digite a sua altura em metros: "));

def calculoIMC(peso, altura):
  res = peso / (altura**2);
  return res;

resFormat = calculoIMC(peso, altura);
print(f"O peso é: {resFormat:,.2f}");
if resFormat < 18.5 :
  print("Aviso: abaixo do peso!");
elif resFormat < 25 :
  print("Aviso: Peso normal!");
elif resFormat < 30 :
  print("Aviso: Sobrepeso!");
else :
  print("Aviso: Obeso!");