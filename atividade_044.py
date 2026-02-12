valor = float(input("Digite o valor do produto aser vendido: "))

print("\nQual é a forma de pagamento?")
print("""\nDinheiro a vista: Digite => D-V
Cartão debito: Digite => C-D
Cartão de credito em 2x: Digite => C-C-2x
Cartão de credito em 3x ou mais: Digite => C-C-3x-M""")

print('''\nDinheiro a vista tem 10% de desconto
Cartão de debito tem 5% de desconto
Cartão de credito em 2x não tem desconto e nem juros
Cartão de credito em 3x tem Juros de 20%''')

forma_de_pagamento = input("\nDigite o tipo de pagamento do produto: ").upper().strip()

if forma_de_pagamento == "D-V":

    desconto = valor - valor * 10 / 100
    print(f"O produto custa {valor:.2f}R$ e com o desconto  de 10% ficou {desconto:.2f}R$")

elif forma_de_pagamento == "C-D":

    desconto = valor - valor * 5 / 100
    print(f"O produto custa {valor:.2f}R$ e com o desconto de 5% ficou {desconto:.2f}R$")

elif forma_de_pagamento == "C-C-2X":

    total = valor / 2
    print(f"O produto custa {valor:.2f}R$ e passou a custar {total:.2f}R$ sem juros")

elif forma_de_pagamento == "C-C-3X-M":

    total = valor + valor * 20 / 100
    total_de_parcelas = int(input("Quantos parcelas? "))
    parcela = total / total_de_parcelas
    print(f"O produto custa {valor:.2f}R$ e foi parcelada em {total_de_parcelas}, tem um juros de 20% que equivale à {total:.2f}, e o produto passou a custar {parcela:.2f}R$")