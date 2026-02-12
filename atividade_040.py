nota = float(input("Qual a nota do aluno? "))
nota2 = float(input("Qual a nota do aluno? "))

media = (nota + nota2) / 2

if media < 5:
    print("Aluno reprovado")

elif media >= 5 and media <= 6.9:
    print("Aluno recuperação")

elif media >= 7:
    print("Aluno aprovado")