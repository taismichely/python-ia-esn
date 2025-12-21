# 2 - Criar um código que registre as notas de alunos e calcular a média da turma.
qtdalunos = int(input("Quantos alunos tem na turma?:\n"))
notas = 0

for i in range(qtdalunos):
    nota = float(input(f"Digite a nota do aluno {i+1}: "))
    notas += nota

media = notas / qtdalunos
print(f"A média da turma é: {media:.2f}")