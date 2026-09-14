import random

palavras = [
    "python",
    "banana",
    "computador",
    "escola",
    "programacao",
    "furadeira",
    "teclado",
    "internet"
]

palavra = random.choice(palavras)

tentativas = 5
letras_acertadas = []
letras_tentadas = []

print("\n--- JOGO DA FORCA ---")
print("Você tem 5 tentativas.")
print("Digite uma letra ou tente uma palavra inteira!")

while tentativas > 0:

    palavra_mostrada = ""

    for letra in palavra:
        if letra in letras_acertadas:
            palavra_mostrada = palavra_mostrada + letra
        else:
            palavra_mostrada = palavra_mostrada + "_"

    print("\nPalavra:", palavra_mostrada)
    print("Tentativas restantes:", tentativas)
    print("Letras tentadas:", letras_tentadas)

    if palavra_mostrada == palavra:
        print("Você acertou a palavra!")
        break

    tentativa = input("Sua tentativa: ").lower()

    if tentativa == "":
        print("Digite alguma coisa.")
        continue

    letras_tentadas.append(tentativa)

    if len(tentativa) > 1:

        if tentativa == palavra:
            print("Boa! Você acertou a palavra!")
            break

        else:
            print("A palavra está errada.")

            for letra in tentativa:
                if letra in palavra:
                    if letra not in letras_acertadas:
                        letras_acertadas.append(letra)

            tentativas = tentativas - 1

    else:

        if tentativa in palavra:

            if tentativa not in letras_acertadas:
                letras_acertadas.append(tentativa)
                print("Boa! Essa letra está na palavra.")
            else:
                print("Você já tentou essa letra.")

        else:
            print("Essa letra não está na palavra.")
            tentativas = tentativas - 1


if tentativas == 0:
    print("\nVocê perdeu!")
    print("A palavra era:", palavra)