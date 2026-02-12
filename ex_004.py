# Estrutura de Condição simples e compostas
''' As condições são diferentes possibilidades que vão aparecer no programa, os operadores lógicos na linguagem python.
Que são o if, else e elif (if = se, else = se não, elif = se não se), que vão determina as diferentes possibilidades que poderão acontecer.
Resumindo, são caminhos (possibilidades diferentes) distintos possíveis de acontecer quando num determinado
o programa. Para auxiliar foi criando operadores logicos, que são and ("e") e or ("ou"). And é usado quando à varios
requisito necessário de se acontecer ao mesmo tempo, dentro da condição if, um exemplo, é uma quando se usa um gps
que mostra um caminho para se seguir. Já or é usado quando uma pode acontecer uma
coisa ou outra, por exemplo, se Otávio entra nessa rua, ele pode ir para direita ou esquerda, se não, segue enfrente '''

#ex:
numero = int(input("Digite um número: "))

if numero > 0:
    print("Positivo")
else:
    print("Negativo")

''' Também tem as condições simplificadas, que podem ser usadas em uma unica linha, colocando dentro dentro do print. A
condição simplificada é recomendado usar quando a estrutura de condição for curta.'''

#ex2:
carro = int(input("Seu carro tem quantos anos: "))

if carro <= 3:
    print("Carro novo")
else:
    print("Carro velho")

print("=====FIM=====")

# Forma simplificada:
carro = int(input("Seu carro tem quantos anos: "))

print("Carro novo" if carro <= 3 else "Carro velho")

print("=====FIM=====")

#ex3
numero = int(input("Digite um número, para identificar se o número é positivo, negativo e par ou impar: "))

if numero > 0:
    print("Positivo e", end=" ")

    if numero % 2 == 0:
        print("Par")

    elif numero % 2 == 1:
        print("Impar")

else:
    print("Negativo")