# Criar programa para:
# - Solicitar pedidos feitos (separados por vírgula)
# - Listar os pedidos feitos
# - Remover o ultimo pedido da lista
# - Exibir a lista atualizada

pedidos = input("Digite os pedidos feitos (separados por vírgula): ").split(",")
print("Pedidos feitos:")
for pedido in pedidos:
    print("-", pedido.strip())

if pedidos:
    pedidos.pop()
    print("Último pedido removido.")

print("Lista atualizada:")
for pedido in pedidos:
    print("-", pedido.strip())
