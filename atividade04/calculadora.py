# 1 - Criar um código que faça uma calculadora que tenha as operações básicas(+,-,*,/).

print("---------------Calculadora básica---------------");
numberone = int(input(f"Digite o primeiro número: "));
numbertwo = int(input(f"Digite o segundo número: "));
unoperator = int(input(f"Escolha o índice da operação:\n1 - Soma\n2 - Subtração\n3 - Multiplicação\n4 - Divisão\n"));

match unoperator:
  case 1:
    res = numberone + numbertwo;
    print(f"O resultado de {numberone} + {numbertwo} é {res}");
  case 2:
    res = numberone - numbertwo;
    print(f"O resultado de {numberone} - {numbertwo} é {res}");
  case 3:
    res = numberone * numbertwo;
    print(f"O resultado de {numberone} x {numbertwo} é {res}");
  case 4:
    res = numberone / numbertwo;
    print(f"O resultado de {numberone} / {numbertwo} é {res}");
  case _:
    print("Unidade inválida");
