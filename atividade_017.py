comprimento = float(input("Digite o comprimento do cateto oposto: "))
comprimento2 = float(input("Digite o comprimento do cateto adjacente: "))

from math import hypot# Faz a hipotenusa
hipotenusa = hypot(comprimento, comprimento2)

print("O valor do comprimento da hipotenusa é {:.2f}".format(hipotenusa))