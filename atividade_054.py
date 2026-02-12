from datetime  import date

maior_de_idade = 0
menor_de_idade = 0

ano_atual = date.today().year

for x in range (7):
    ano = int(input(f"Digite o ano que {x+1}ª nascimento: "))
    idade = ano_atual - ano
    if idade >= 21:
        maior_de_idade += 1

    else:
        menor_de_idade += 1

print(f"{maior_de_idade} já são maior de idade")
print(f"{menor_de_idade} ainda são menores de idade")