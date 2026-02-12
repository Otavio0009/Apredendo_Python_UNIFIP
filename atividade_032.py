ano = int(input("Digite o ano para saber se é bissexto: "))

if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:

    print("O ano {} é bissexto".format(ano))

else:
    print(f"Este ano não é {ano} bissexto ")