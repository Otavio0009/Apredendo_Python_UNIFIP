numero, numero2, numero3 = map(int, input("Digite três números distintos: ").split())

if numero > numero2 > numero3 :
    print("O maior número digitado foi {}".format(numero))
    print("O menor número digitado foi {}".format(numero3))

if numero > numero3 > numero2:
    print("O maior número digitado foi {}".format(numero))
    print("O menor valor digitado foi {}".format(numero2))

if numero2 > numero > numero3:
    print("O maior o numero digitado  foi {}".format(numero2))
    print("O menor o numero digitado foi {}".format(numero3))

if numero2 > numero3 > numero:
    print("O maior o numero digitado  foi {}".format(numero2))
    print("O menor o numero digitado foi {}".format(numero))

if numero3 > numero > numero2:
    print("O maior o numero digitado  foi {}".format(numero3))

if numero3 > numero2 > numero:
    print("O maior o numero digitado  foi {}".format(numero3))
    print("O menor o numero digitado foi {}".format(numero))
