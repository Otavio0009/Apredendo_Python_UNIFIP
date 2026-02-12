nome = input("Qual o seu nome? ")

# Acrecentado um valor x dentro das chaves vai aumentar a quantidade de caracteres dentro:
# {:x}

# ex:
print("Olá {:20}! Tudo bem?".format(nome))

# Também pode colocar os sinais de "<" e ">" para mostra a posição onde vai almentar a quantidade de caracteres se é para direita ">" ou esqueda "<"
# {:<x} e {:>x}

#ex:
print("Olá {:>20}! Tudo bem?".format(nome))# Direita
print("Olá {:<20}! Tudo bem?".format(nome))# Esquerda

# Usando "^" centraliza a palavra na quantidade de caracteres
#{:^x}

#ex:
print("Olá {:^20}! Tudo bem?".format(nome))

#OBS:
'''SE COLOCAR CALQUER FIGURA DETRO DE UM DAS EXPREÇÕES {:<x}, {:>x} ou {:^x}, ELA SERA REPETIDA x VEZES'''

# ex:
print("Olá {:=^20}! Tudo bem?".format(nome))# Fica
print("Olá {:=<20}! Tudo bem?".format(nome))
print("Olá {:=>20}! Tudo bem?".format(nome))

# Colocando (end='') dentro do print vai colocar todos os prints na mesma linha e dando espaço dentro das aspaças também vai dar na espreção
# print(x, end='') ou print(x, end=' ')

#ex:
print("Olá {:^20}! Tudo bem?".format(nome), end=" ")# Tem como colocar figuras dentro do end. ex: print("Olá {:^20}! Tudo bem?".format(nome), end=" *** ")
print("Olá {}! Tudo bem?".format(nome))                                                     # ex: print("Olá {}! Tudo bem?".format(nome))

# Também tem com crebar a linha entre os prints
# \n

#ex:
print("\nOlá {:=^20}! Tudo bem?".format(nome))
print("\nOlá {:=<20}! Tudo bem?".format(nome))
print("\nOlá {:=>20}! Tudo bem?".format(nome))

# A função pow serve para tira a potenciação de um número, com qualquer base. Também pode tirara a raiz de um numero
# pow(x, x), raiz = pow(x, (1/2))

#ex:
numero = int(input("\nDigite um número: "))
print(f"A potenciação de {numero} digitado foi", pow(numero, 2))
print(f"A raiz quadrada de {numero:.2f} vale", pow(numero, (1 / 2)))