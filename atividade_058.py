from random import randint
from time import sleep

computador = randint(0, 10)

print("===================JOGO DE ADIVINHAÇÃO===================")
sleep(2)

print("\nTENTE ADIVINHAR OS MESMO NÚMERO QUE O COMPUTADOR PENSOU!")
sleep(2)

acertos = False
palpite = 0

while not acertos:

    jogador = int(input("Digite um número entre 0 e 10: "))
    palpite += 1

    print("=" * 35)
    print("Vamos ver se você acertou ou errou!")
    print("=" * 35)
    sleep(2)

    if jogador == computador:
        acertos = True
    else:
        if jogador < computador:
            print("Mais... Tente de novo!")
        else:
            print("Menos... Tente de novo!")

print("Acertou! Com {} tentativas".format(palpite))