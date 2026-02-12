altura = float(input("Digite a altura em metros de uma parede: "))
largura = float(input("Digite a largura em metros de uma parede: "))

area = altura * largura
tinta = area / 2

print("A area da parede é de {:.2f} e vai precisar de {:.2f} litros de tinta.".format(area, tinta))