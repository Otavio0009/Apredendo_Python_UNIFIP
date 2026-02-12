numero = int(input("Digite um número que você desejá converter para binario, octal ou hexadecimal: "))

print("Agora digite um 1 para binario, 2 para octal ou 3 para hexadecimal")
convencao = int(input())

if convencao == 1:
    print(f"{numero} convertido para binario é {bin(numero)}")

elif convencao == 2:
    print(f"{numero} convertido para octal é {oct(numero)}")

elif convencao == 3:
    print(f"{numero} convertido para hexadecimal {hex(numero)}")

else:
    print("Não tem essa opção")
