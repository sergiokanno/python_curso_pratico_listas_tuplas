# criar um programa que pergunte o item desejado e 
# verifique se ele está na lista de itens abaixo.
# despensa = ['arroz', 'feijão', 'óleo']
# Caso o item não esteja na lista, 
# o programa deve informar que ele precisa ser comprado.

despensa = ['arroz', 'feijão', 'óleo']
item = input("Digite o item desejado: ")

if item in despensa:
    print("O item está na despensa.")
else:
    print("O item não está na despensa. Você precisa comprar.")
