from random import randint

intens = ["pedra", "papel", "tesoura"]
computador = randint(0, 2)

print('''Escolha entre 
0 = pedra
1 = papel
2 = tesoura''')

jogador = int(input("Digite sua escolha: "))

if computador == 0:
    if jogador == 0:
        print("Empate")

    elif jogador == 1:
        print("computador ganhou")

    elif jogador == 2:
        print("jogador venceu")

    else:
        print("Jogada invalido")

elif computador == 1:
    if jogador == 0:
        print("computador ganhou")

    elif jogador == 1:
        print("Empate")

    elif jogador == 2:
        print("jogador venceu")

    else:
        print("Jogada invalido")

elif computador == 2:
    if jogador == 0:
        print("computador ganhou")

    elif jogador == 1:
        print("jogador venceu")

    elif jogador == 2:
        print("Empate")

    else:
        print("Jogada invalido")