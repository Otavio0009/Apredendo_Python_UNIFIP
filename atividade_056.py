soma = 0
nome_do_home_mais_velho = ""
menor = 0
maior = -999999

for x in range(4):
    nome = input(f"Digite o {x+1}ª nome: ").capitalize()
    sexo = input(f"Digite o {x+1}ª sexo. Masculino digite a letra 'M' e 'F' para feminino: ").upper()
    idade = int(input(f"Digite a idade da {x+1}ª: "))

    soma += idade

    if sexo == "F":
        if idade < 20:
            menor += 1

    if sexo in "M" and x == 1:
        maior = idade
        nome_do_home_mais_velho = nome

    if sexo in "M" and idade > maior:
        maior = idade
        nome_do_home_mais_velho = nome

media = soma / 4
print(f"A media de idade do grupo é de {media:.2f} anos. O nome do homem mais velho é {nome_do_home_mais_velho} e tem {maior} anos. A a quantidade de mulheres menores de 20 anos é {menor}")