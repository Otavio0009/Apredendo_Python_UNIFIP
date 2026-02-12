# Importação de biblioteca:
# Tem com importar várias bibliotecas dentro do python, que usa o import, onde facilita na ora de programar.
# Usando apenas o import, você pode importar várias funções e o salas.
# Já usando from antes da biblioteca que você deseja importar, vai conseguir importar uma unica ou mais função desejada, vai depender de que for pedido.

# Um exemplo de biblioteca é a math, que é uma biblioteca matematica.

'''A varis funções dentro da biblioteca math uma delas é a sqrt (RAIZ QUADRADA), tmabém tem ceil, floor, trunc, pow, factorial, hypot, etc.
A função ceil serve para arrendondar o número para cima.
Floor é o inversso de ceil arredonda para baixo.
A função pow serve para tira a potenciação de um número, com qualquer base.
A função sqrt tira a raiz quadrada de um número.'''

#ex:
import math

numero = int(input("Digite um número: "))

raiz = math.sqrt(numero)
print("{} número tem a raiz quadrada {:.1f}".format(numero, math.ceil(raiz)))

# Para importar apenas a função sqrt semprecisar usar math.função(variavel) usa-se o from.

#ex:
from math import sqrt, floor

numero = int(input("\nDigite um número: "))

raiz = sqrt(numero)

print("{} número tem a raiz quadrada {:.1f}".format(numero, floor(raiz)))

# Outro exemplo de biblioteca é a random, pode gerara números aleatorios
'''Usando random.random() vai gerar um número aleatorio entre 0 e 1.
Já usando random.randint(x, y) você pode escolher entre 0 a infinitos número inteiros para colocar entre x(inicio) e y(final),
e essa função vai ficar gerando números aleatorios entre x e y.'''

#ex:

import random

numero = random.random()

print(numero)

#ex:
from random import randint

numero = randint(1, 10)

print(numero)

# No random tem um duas funções que seleciona str dentro de listas, que são choices e sample.
'''O sample altera as str das lista, modificando a posição das str dentro da lista aleatoriamente.'''
#ex:
import random
lista_sorteados = ["Oleo", "Carne ceca", "Manteiga"]

lista = random.sample(lista_sorteados, 2)

print(lista)

'''Já o choices, seleciona uma unica str dentro de uma lista definida aleatoriamente ou já definida.'''
#ex:
import random

lista = []

for c in range(4):
    nome = input("Digite um nome: ")
    lista.append(nome)
sorteio = random.choice(lista)
print(sorteio)

# outro ex:
import random

nome = input("Qual é o nome do primeiro aluno? ")
nome2 = input("Qual é o nome do segundo aluno? ")
nome3 = input("Qual é o nome do terceiro aluno? ")
nome4 = input("Qual é o nome do quarto aluno? ")

lista = [nome, nome2, nome3, nome4]
aluno = random.choice(lista)
print("O aluno(a) escolhido(a) foi", aluno)