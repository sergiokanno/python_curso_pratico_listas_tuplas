# Criar programa para:
# - Solicitar uma lista de dados (Nome, Idade, Nota) de alunos (separados por vírgula)
# - Exibir separadamente para cada aluno no formato abaixo:
# Aluno: Nome
# Idade: Idade
# Nota: Nota

dados = input("Digite os dados do aluno no formato Nome, Idade, Nota separados por vírgula: ").split(", ")

for i in range(0, len(dados), 3):
    nome, idade, nota = dados[i], int(dados[i + 1]), float(dados[i + 2])
    print()
    print(f"Aluno: {nome}")
    print(f"Idade: {idade}")
    print(f"Nota: {nota}")
