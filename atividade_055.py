maior = -99999999999999999999
menor = 999999999999999999999


for x in range(5):
    peso = float(input(f"Digite o pese da {x+1}ª pessoa: "))

    if peso > maior:
        maior = peso

    elif peso < menor:
        menor = peso

print(f"O maior peso lido foi de {maior:.2f} e o menor foi {menor:.2f}")
