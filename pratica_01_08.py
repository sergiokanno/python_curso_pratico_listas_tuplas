# Criar um programa que solicite uma lista inicial, 
# permita a inserção de um novo nome em uma posição escolhida e 
# exiba a lista atualizada
# Exemplo de Entrada:
# Lista atual de convidados: ['Ana', 'Pedro', 'Carlos']
# Digite o nome do novo convidado: João
# Digite a posição na qual deseja inserir o convidado: 2
# Exemplo de Saída:
# Lista atualizada de convidados: ['Ana', 'João', 'Pedro', 'Carlos']
# Autor: ChatGPT
def main():
    # Lista inicial de convidados
    listaInicial = input("Lista inicial (separados por vírgula): ")
    convidados = listaInicial.split(", ")
    print("Lista atual de convidados:", convidados)
    
    # Solicitar o nome do novo convidado
    novo_convidado = input("Digite o nome do novo convidado: ")
    
    # Solicitar a posição para inserir o novo convidado
    posicao = int(input("Digite a posição na qual deseja inserir o convidado (0 a {}): ".format(len(convidados) - 1)))
    
    # Inserir o novo convidado na posição especificada
    if 0 <= posicao <= (len(convidados) - 1):
        convidados.insert(posicao, novo_convidado)
        print("Lista atualizada de convidados:", convidados)
    else:
        print("Posição inválida. A lista permanece inalterada:", convidados)
        
main()
