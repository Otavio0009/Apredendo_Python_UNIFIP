a, b, c = map(float, input("Digite o valor dos três lados do triângulo: ").split())

if a + b > c and a + c > b and b + c > a:
    print("Pode forma um triângulo")

    if a == b != c or a == c != b or b == c != a:
        print("Triângulo Isósceles")

    elif a != b != c:
        print("Triângulo Escaleno")

    elif a == b == c:
        print("Triângulo Equilátero")

else:
    print("Não pode forma um triângulo")