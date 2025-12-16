# 1 - Saudação
print("Boa noite!");

# 2 - Calculadora de soma
print("-------------------------------------------------")
def soma(a, b):
  res = a + b;
  return res;

print(f"A soma de 12 + 14: {soma(12, 14)}");

# 3 - Calculadora de volume
print("-------------------------------------------------")
def vol(a, b, c):
  res = a * b * c;
  return res;

res = vol(12, 14, 20)
print("Volume de uma caixa retangular.")
print("Comprimento: 12 cm,  largura: 14 cm, altura: 20 cm")
print(f"Volume: {res} cm³")

print("-------------------------------------------------")
# Soma total de compra infantil
produto = "Cadeira infantil";
preco = 12.40;
quantidade = 3;

res = preco * quantidade;

print(f"Produto: {produto}")
print(f"Preço: R$ {preco:,.2f}")
print(f"Quantidade: {quantidade}")
print(f"Total: R$ {res:,.2f}")
