# Criar um programa que permita substituir um nome por outro, na lista abaixo:
# ['Ana', 'Carlos', 'Pedro']
# - O programa deve solicitar o nome a ser substituído e o novo nome.
nomes = ['Ana', 'Carlos', 'Pedro']
print("Nomes atuais:", nomes)

nome_antigo = input("Digite o nome a ser substituído: ")
nome_novo = input("Digite o novo nome: ")
if nome_antigo in nomes:
    nomes[nomes.index(nome_antigo)] = nome_novo
    print("Nome substituído com sucesso!")
else:
    print("Nome não encontrado.")
# - Caso o nome a ser substituído não exista na lista, o programa deve informar que o nome não foi encontrado.
print("Nomes atuais:", nomes)
