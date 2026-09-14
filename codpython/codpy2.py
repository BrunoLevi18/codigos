import random

jogar = "s"

while jogar == "s":

    numero = random.randint(0, 1000)
    tentativas = 15

    print("\n--- JOGO DE ADIVINHAÇÃO ---")
    print("Adivinhe o número entre 0 e 1000!")
    print("Você tem 15 tentativas.")

    while tentativas > 0:

        palpite = int(input("\nDigite seu palpite: "))

        if palpite == numero:
            print("Parabéns! Você acertou!")
            break

        elif palpite < numero:
            print("O número é maior!")
        else:
            print("O número é menor!")

        tentativas = tentativas - 1

        print("Tentativas restantes:", tentativas)

    if tentativas == 0:
        print("\nVocê perdeu!")
        print("O número era:", numero)

    jogar = input("\nQuer jogar novamente? (s/n): ").lower()

print("\nFim do jogo!")