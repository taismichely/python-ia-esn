senha = input("Digite a sua senha: ")

if len(senha) >= 8 and any(char.isdigit() for char in senha):
    print(f"Senha {senha} válida e segura!")
else:
    print("A senha deve ter pelo menos 8 caracteres e conter pelo menos um número.")