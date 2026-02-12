# Estrutura de repetição for

''' A estrutura de repetição for é usado quando há uma certa quantidade de passos já determinada, por exemplo, quando
você vai algum lugar ou pegar algo que já sabe a sequência ou a distância necessaria para fazer isso, outro exemplo é
algo que vai fazer várias vezes, mas para não ter que colocar algo repetidas vezes que já sabe usa-se o for. A estrutura
de repetição também pode ter dentro dela as estruturas de condições que vaõ auxiliar caso aja algum empecilho que
poderão acontecer, resumindo if, elif e else pode ser usados numa estrutura de repetição. A semântica do for é assim
for x in range(y):, OBS(x = é o contador, contador é o armazenador, y = quantidade de repetições que serão feitas).
Lembrando que sempre vai começar no número 0 e vai até o y.'''

#ex:

for x in range(10):
    print(x)

#ex2: Faça um programa que peça uma número x e diga a tabuada dele, tirando o 0
numero = int(input("\nDigite um número que você quer saber a tabuada dele: "))

for x in range(1, 11):
    mutiplicacao = x * numero
    print(f"{x} x {numero} = {mutiplicacao}")

print()

#ex3:
for x in range(9):
    print("Otávio")
print("FIM")

'''Para fazer uma contagem regressiva usando for, você coloca dentro do renge assim (y, 0, -1), onde vai subtraindo 1 até chegar no limite'''

for x in range(9, 0, -1):
    print(x)
print("BOM!!!")

# Para chegar até 0, você coloca de y até -1 e subtraindo por -1:
for x in range(9, -1, -1):
    print(x)
print("BOM!!!")

''' Fazendo (x, y, z) dentro do renge o z enforma a quantidade de pulos vão ser dados'''

for x in range(0, 82, 9):
    print(x)

#ex4:
i = int(input("Início: "))
f = int(input("Fim: "))
p = int(input("Pulo: "))

for x in range(i, f+1, p):
    print(x)
print("FIM")
#ex5:

soma = 0

for x in range(4):
    numero = int(input("\nDigite um número: "))
    soma += numero

print(soma)