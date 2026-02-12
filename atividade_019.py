import random

nome = input("Qual é o nome do primeiro aluno? ")
nome2 = input("Qual é o nome do segundo aluno? ")
nome3 = input("Qual é o nome do terceiro aluno? ")
nome4 = input("Qual é o nome do quarto aluno? ")

lista = [nome, nome2, nome3, nome4]
aluno = random.choice(lista)
print("O aluno(a) escolhido(a) foi", aluno)