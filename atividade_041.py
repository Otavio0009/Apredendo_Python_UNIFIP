from datetime import datetime

ano_de_nascimento = int(input("Em que ano você nasceu? Atleta. "))

atual = datetime.now().year

idade = atual - ano_de_nascimento

if 0 < idade <= 9:
    print("Você é um atleta Mirim")

elif 9 < idade <= 14:
    print("Você é um atleta Infantil")

elif 14 < idade <= 19:
    print("Você é um atleta Junior")

elif 19 < idade <= 20:
    print("Você é um atleta Sênior")

elif idade > 20:
    print("Você é um atleta Master")

else:
    print("Você ainda não tem idade")