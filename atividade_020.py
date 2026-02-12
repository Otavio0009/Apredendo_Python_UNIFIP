import random
nome = input("Qual é o nome do primeiro aluno? ").capitalize()
nome2 = input("Qual é o nome do segundo aluno? ").capitalize()
nome3 = input("Qual é o nome do terceiro aluno? ").capitalize()
nome4 = input("Qual é o nome do quarto aluno? ").capitalize()

lista = [nome, nome2, nome3, nome4]
aluno = random.sample(lista, 4)
print("A horden escolhida da apresentação foi", aluno)