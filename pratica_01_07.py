# Criar um programa que solicite duas listas dos estoques e 
# gere uma lista unificada.
# Exemplo de Entrada:
# Produtos do estoque 1 (separados por vírgula): Arroz, Feijão, Macarrão
# Produtos do estoque 2 (separados por vírgula): Óleo, Sal, Açúcar
# Exemplo de saída:
# ('Arroz', 'Feijão', 'Macarrão', 'Óleo', 'Sal', 'Açúcar')
estoque1 = input("Produtos do estoque 1 (separados por vírgula): ")
estoque2 = input("Produtos do estoque 2 (separados por vírgula): ")
estoque1 = estoque1.split(", ")
estoque2 = estoque2.split(", ")
estoque_unificado = tuple(estoque1 + estoque2)
print(estoque_unificado)
