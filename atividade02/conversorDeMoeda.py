# Conversor de Moeda
valor = 100;
taxaDolar = 5.20;
taxaEuro = 6.15;

valorDolar = valor / taxaDolar;
valorEuro = valor / taxaEuro;

print(f"Valor de R$ {valor} reais em dolár: $ {round(valorDolar, 2)}")
print(f"Valor de R$ {valor} reais em euro: € {round(valorEuro, 2)}")