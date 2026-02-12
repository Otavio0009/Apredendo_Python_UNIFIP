km_pecorridos = float(input("Quantos km foram pecorridos pelo carro alugado: "))
tempo_de_alugel = int(input("Qual foi a quantidade de dias que você passou com o carro alugado: "))

preco_de_dias = tempo_de_alugel * 60
print("O alugeo por dias foi de {:.2f} R$".format(preco_de_dias), end=" ")

preco_km = km_pecorridos * 0.15
print(", alugeo por km foi de {:.2f} R$".format(preco_km), end=" ")

preco_total = preco_de_dias + preco_km
print(". O total a pagar é de {:.2f} R$".format(preco_total))