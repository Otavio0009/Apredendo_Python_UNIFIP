altura = float(input("Digite a sua altura: "))
peso = int(input("Digite o sue peso: "))

imc = peso / (pow(altura, 2))

if imc < 18.5:
    print("Abaixo do peso")

elif imc >= 18.5 and imc <= 25:
    print("Peso ideal")

elif imc >= 25 and imc <= 30:
    print("Sobrepeso")

elif imc >= 30 and imc <= 40:
    print("Obesidade")