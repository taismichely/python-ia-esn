# Calculadora de desconto 
produto = "Camiseta";
preco = 50;
desconto = 0.2;

def calcDEsconto (valor, desconto):
  valorDesconto = valor * desconto;
  res = preco - valorDesconto;
  return res;

resposta = calcDEsconto(preco, desconto);
print(f"O produto {produto} de R$ {preco:,.2f} está com 20% de desconto por apenas R$ {resposta:,.2f}");
