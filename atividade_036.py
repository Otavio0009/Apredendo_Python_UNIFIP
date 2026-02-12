valor_da_casa = float(input("Qual o valor da casa que você deseja comprar: "))
salario = float(input("Qual é o seu salário mensal: "))
pagamentos_anual = int(input("Em quantos anos você deseja pagar: "))

minimo = salario * 30 / 100

prestacao = valor_da_casa / (pagamentos_anual * 12)

if prestacao <= minimo:
    print("O empréstimo foi concedido!")
    print("Pra pagar umas casa de R${:.2f} em {} anos".format(valor_da_casa, pagamentos_anual), end=" ")
    print("a prestação será de R${:.2f}".format(prestacao))

else:
    print("O empréstimo foi negado!")
    print("Pra pagar umas casa de R${:.2f} em {} anos".format(valor_da_casa, pagamentos_anual), end=" ")
    print("a prestação será de R${:.2f}".format(prestacao))
    print("O seu salário não cobre as parcelas do empréstimo!")