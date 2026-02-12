numero_fatorial = int(input("Digite um numero para sabermos seu fatorial: "))

fatorial = numero_fatorial
mutiplicacao = 1

print(f"Calculando {numero_fatorial}! = ", end="")

while fatorial > 0:
    print(f"{fatorial}", end="")
    print(" x " if fatorial > 1 else " = ", end="")

    mutiplicacao *= fatorial
    fatorial -= 1

print(mutiplicacao, end="")

#Desafio extra!

'''numero = int(input("Digite um numero: "))
mutiplicacao = 1

print(f"Calculando {numero}! = ", end="")

for x in range(numero, 0, -1):

    print(f"{x}", end="")
    print(" x " if x > 1 else " = ", end="")

    mutiplicacao *= x

print(mutiplicacao, end="")'''