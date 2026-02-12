produto = float(input("Digite quanto custa o preço do produto: "))

desconto = produto - ((produto * 5) / 100)

print("O preço do pruduto era de {:.2f} R$ e passou acustar depois do 5% desconto {:.2f} R$.".format(produto, desconto))