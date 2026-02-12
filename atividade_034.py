salario = float(input("informe o seu salário: "))

if salario >= 1250.00:

    aumento = salario * 0.10
    salario_atual= salario + aumento
    print("Você recebeu um aumento de {:.2f} no seu salário que equivale a 10%, e vai passar a receber {:.2f}".format(aumento, salario_atual))

else:

    aumento = salario * 0.15
    salario_atual= salario + aumento
    print("Você recebeu um aumento de {:.2f} no seu salário que equivale a 15%, e vai passar a receber {:.2f}".format(aumento, salario_atual))