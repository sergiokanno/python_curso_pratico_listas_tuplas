# Criar programa para:
# - Solicitar uma lista de notas (separadas por vírgula)
# - Listar as notas informadas
# - Calcular a media das notas informadas
# - Listar as notas acima da média
def main():
    notas_input = input("Digite as notas separadas por vírgula: ")
    notas = [float(nota.strip()) for nota in notas_input.split(",")]

    print("\nNotas informadas:")
    for nota in notas:
        print(nota)

    media = sum(notas) / len(notas)
    print(f"\nMédia das notas: {media:.2f}")

    notas_acima_media = [nota for nota in notas if nota > media]
    print("\nNotas acima da média:")
    for nota in notas_acima_media:
        print(nota)
if __name__ == "__main__":
    main()
