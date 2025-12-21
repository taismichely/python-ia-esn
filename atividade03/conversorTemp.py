print("------------------Conversão de temperatura-------------------");
temp = float(input("Digite a tempetura: "));
unAtual = int(input("Digite o número da unidade de origem:\n1 - °C\n2 - °F\n3 - K\n"));
unConvert = int(input("Digite o número da unidade que deseja converter:\n1 - °C\n2 - °F\n3 - K\n"));

if unAtual == 1:
  match unConvert:
    case 2:
      res = (temp * 1.8) + 32;
      print(f"A conversão de °C para °F: {res}°F");
    case 3:
      res = temp + 273.15;
      print(f"A conversão de °C para K: {res}K");
    case _:
      "Unidade inválida";

if unAtual == 2:
  match unConvert:
    case 1:
      res = (temp - 32) / 1.8;
      print(f"A conversão de °F para °C: {res}°C");
    case 3:
      res = (temp - 32) * 5/9 + 273.15;
      print(f"A conversão de °F para K: {res}K");
    case _:
      "Unidade inválida";

if unAtual == 3:
  match unConvert:
    case 1:
      res = temp - 273.15;
      print(f"A conversão de K para °C: {res}°C");
    case 2:
      res = (temp - 273.15) * 9/5 + 32;
      print(f"A conversão de K para °C");
    case _:
      "Unidade inválida";


