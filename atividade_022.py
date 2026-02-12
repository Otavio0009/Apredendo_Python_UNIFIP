nome = input("Digite o seu nome completo: ").strip()

print("O seu nome é {}, e com todas as letras maiúsculas fica {}".format(nome, nome.upper()))
print("O seu nome é {}, e com todas as letras minúsculas fica {}".format(nome, nome.lower()))
print("E o seu nome tem {} letras sem contar os espaços".format(len(nome) - nome.count(" ")))
nome = nome.split()
print("O seu primeiro nome é {} e tem {} letras".format(nome[0] , len(nome[0])))
