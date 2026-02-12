viagem = float(input("Digite a distancia da viagem em [Km/h]: "))

if viagem <= 200:

    passagem = viagem * 0.50

    print("A passagem vai custar {:.2f} R$".format(passagem))

else:

    passagem = viagem * 0.45

    print("A passagem vai custar {:.2f} R$".format(passagem))