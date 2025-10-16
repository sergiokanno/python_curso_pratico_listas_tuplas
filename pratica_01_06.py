# criar um programa que permita registrar vários voluntários e 
# exiba a lista completa no final.
# Quando for digitado a palavra sair o programa deve ser finalizado.
voluntarios = []
while True:
    nome = input("Digite o nome do voluntário (ou 'sair' para finalizar): ")
    if nome.lower() == 'sair':
        break
    voluntarios.append(nome)

print("Lista de voluntários:")
for v in voluntarios:
    print(f"- {v}")
