# Criar um programa que solicite como entrada uma lista de notas.
# Essa lista precisa ser ordenada em ordem crescente.
# Exemplo de entrada: [85, 70, 90, 60, 75]
# Exemplo de saida  : [60, 70, 75, 85, 90]

notas = input("Digite uma lista de notas separadas por vírgula: ")
notas = [int(nota) for nota in notas.split(",")]
notas.sort()
print(notas)
