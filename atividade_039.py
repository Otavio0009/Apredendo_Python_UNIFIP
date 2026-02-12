from datetime import date

ano = int(input("Digite o ano que você nasceu: "))

atual = date.today().year

idade = atual - ano

if idade == 18:
    print(f"É a hora de se alistar, você tem {idade} anos")

elif idade > 18:
    print(f"Já passou do tempo do alistamento, você tem {idade} anos, passou {idade - 18} anos")

else:
    print(f"Você tem {idade} anos e não precisa se alistar, faltam {18 - idade} anos para se alistar")