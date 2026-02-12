soma = 0
cont = 0

for x in range(1, 501):
    if x % 2 != 0:
        if x % 3 == 0:
            soma += x
            cont += 1

print(f"A soma entre todos os {cont} impares e múltiplos de 3 foi {soma}")