# Estrutura de repetição while
'''
A estrutura de repetição while é parecida com o for, tendo as suas principais diferenças no contexto que
vão ser utilizados. O while é utilizado quando não tem uma quantidade de vezes predeterminada para ser repetidas,
resumindo você utiliza quando não sabe o limite, outra diferença é que o while não se utiliza "in range()",
mas sim um contador para parar a repetição, se não tiver o laço vai ser executado infinitamente sem parar.
While em português é enquanto.
A estrutura while:

y = "um determinado valor"
cont = x
while cont < y:
    cont += 1
print(cont)

Dentro do while tem como usar if elif else:

y = "um determinado valor"
cont = x
while cont < y:
    if y % 2 == 0:
    cont += 1
print(f"A {cont} numero pares")
'''

#ex:

cont = 0

while cont < 10:
    print(cont)
    cont += 1
print("FIM")

#ex2:

numero = int(input("Digite um número: "))
cont = 0
while cont < 10:
    cont += 1
    mutiplicacao = cont * numero
    print(f"{cont} x {numero} = {mutiplicacao}")

#ex3:

n = 1
while n != 0:
    n = int(input("Digite um número: "))
print("Fim")

#ex4:

resposta = "Sim"
while resposta == "Sim":
    n = int(input("Digite um número: "))
    resposta = input("Quer continuar? (Sim/Não): ").capitalize()
print("Fim")

#ex5:

n = 1
par, impar = 0, 0
while n != 0:
    n = int(input("Digite um número: "))
    if n != 0:
        if n % 2 == 0:
            par += 1
        else:
            impar += 1
print(f"Você digitou {par} números pares e {impar} impares")

print("Fim")