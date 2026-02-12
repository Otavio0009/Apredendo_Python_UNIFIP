from time import sleep

numero = int(input("Digite um numero: "))
numero_2 = int(input("Digite outro numero: "))

opcao = 0
while opcao != 5:

    sleep(1)

    print("=-=-" * 10)
    print("[1] Somar")
    print("[2] Multiplicar")
    print("[3] Maior")
    print("[4] Novos números")
    print("[5] Sair")
    print("=-=-" * 10)

    sleep(1)

    opcao = int(input("<<<<<<< Digite sua opção: "))
    print("=-=-" * 10)

    if opcao == 1:
        soma = numero + numero_2
        print(f"A soma entre {numero} + {numero_2} = {soma}")

    elif opcao == 2:
        mutiplicacao = numero * numero_2
        print(f"A multiplicaçaõ entre {numero} * {numero_2} = {mutiplicacao}")

    elif opcao == 3:
        if numero > numero_2:
            print(f"O maior número é primeiro = {numero}")

        elif numero < numero_2:
            print(f"O maior número é o segundo = {numero_2}")

        else:
            print(f"São iguais!")

    elif opcao == 4:
        print("Digite outros números")
        numero = int(input("Digite um numero: "))
        numero_2 = int(input("Digite outro numero: "))

    elif opcao == 5:
        print("Finalizando...")

    else:
        print("Não existe essa opção. Tente novamente!")

sleep(1)

print("Fim. Volte sempre!")