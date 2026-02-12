nome = input("Digite um palíndromo: ").upper().strip()
palavra = nome.split()
junto = ''.join(palavra)
inverso = ''
for l in range(len(junto)-1, -1, -1):
    inverso += junto[l]
if inverso == junto:
    print(f"{nome} é um Palíndromo, ela invertida é {inverso}")
else:
    print("Essa palavra não é um Palíndromo")
