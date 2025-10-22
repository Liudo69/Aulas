import random

# Lista de palavras (você pode adicionar mais)
palavras = [
    "python", "desenvolvedor", "inteligencia", "computador",
    "internet", "algoritmo", "programacao", "teclado",
    "monitor", "software", "hardware"
]

# Desenhos da forca (ASCII Art)
estagios = [
    '''
     +---+
     |   |
         |
         |
         |
         |
    =========''', '''
     +---+
     |   |
     O   |
         |
         |
         |
    =========''', '''
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========''', '''
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========''', '''
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========''', '''
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========''', '''
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    ========='''
]

def escolher_palavra():
    return random.choice(palavras).lower()

def jogar_forca():
    print("🎮 Bem-vindo ao Jogo da Forca!")
    palavra = escolher_palavra()
    letras_descobertas = ['_' for _ in palavra]
    letras_erradas = []
    tentativas = 0
    max_tentativas = len(estagios) - 1

    while tentativas < max_tentativas and '_' in letras_descobertas:
        print(estagios[tentativas])
        print("Palavra: ", ' '.join(letras_descobertas))
        print("Letras erradas: ", ', '.join(letras_erradas))

        letra = input("Digite uma letra: ").lower()

        if not letra.isalpha() or len(letra) != 1:
            print("❗ Digite apenas uma letra.")
            continue

        if letra in letras_descobertas or letra in letras_erradas:
            print("⚠️ Você já tentou essa letra.")
            continue

        if letra in palavra:
            for i in range(len(palavra)):
                if palavra[i] == letra:
                    letras_descobertas[i] = letra
            print("✅ Boa! Letra correta.")
        else:
            tentativas += 1
            letras_erradas.append(letra)
            print("❌ Letra errada!")

    # Fim do jogo
    if '_' not in letras_descobertas:
        print("🎉 Parabéns! Você acertou a palavra:", palavra)
    else:
        print(estagios[tentativas])
        print("💀 Você perdeu! A palavra era:", palavra)

# Inicia o jogo
if __name__ == "__main__":
    jogar_forca()