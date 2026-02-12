soma = 0
cont = 0

for x in range(6):
    numero = int(input("Digite 6 números inteiros: "))
    if numero % 2 == 0:
        soma += numero
        cont += 1
print("A soma de", cont, "pares foi", soma)