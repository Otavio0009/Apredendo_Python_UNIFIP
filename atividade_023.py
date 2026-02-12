numero = input("Digite um número: ")

print(numero)
print("Unidade: {}".format(numero[-1]))
print("Dezena: {}".format(numero[-2]))
print("Centena: {}".format(numero[-3]))
print("Milhar: {}".format(numero[-4]))

''' Forma matematica de resolver
numero = int(input("Digite um numero: "))

print(numero)
unidade = numero // 10
cont = numero % 10
print("Unidade:", cont)

dezena = numero // 10 % 10
print("Dezena:", dezena)

centena = numero // 100 % 10
print("Centena:", centena)

milhar = numero // 1000 % 10
print("Milhar:", milhar)'''