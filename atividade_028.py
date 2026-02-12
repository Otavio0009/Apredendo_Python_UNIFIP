from random import randint
from time import sleep

computador = randint(0, 5)

print("===================JOGO DE ADIVINHAÇÃO===================")
sleep(2)

print("\nTENTE ADIVINHAR OS MESMO NÚMERO QUE O COMPUTADOR PENSOU!")
sleep(2)

numero = int(input("\nDigite um número inteiro entre 0 a 5: "))

print("=" * 35)
print("Vamos ver se você acertou ou errou!")
print("=" * 35)
sleep(2)

if numero == computador:
    print("Você acertou!")
    print("Eu também pensei nesse número!")
else:
    print("Você perdeu!")
    print("eu pensei no número {} não {}".format(computador, numero))

print("{:=^56}".format("FIM"))
sleep(2)