velocidade = float(input("Qual foi a velocidade que seu carro estava [Km/h]: "))

if velocidade > 80:

    print("Você estava a uma velocidade de {:.2f} Km/h.".format(velocidade))
    print("Você foi multado por passar do limite de velocidade na pista que é 80km/h.")

    multa = (velocidade - 80) * 7

    print(f"\nVocê vai pagar {multa:.2f} R$")

else:

    print("Você estava a uma velocidade de {:.2f} Km/h.".format(velocidade))
    print("Dirija com cuidado! Tenha um bom dia!")