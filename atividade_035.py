a, b, c = map(float, input("Digite o valor dos três lados do triângulo: ").split())

if a + b > c and a + c > b and b + c > a:
    print("Pode forma um triângulo")

else:
    print("Não pode forma um triângulo")