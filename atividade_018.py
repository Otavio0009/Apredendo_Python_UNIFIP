angulo = float(input("Digite o ângulo: "))

from math import cos, sin, tan #Faz o cosseno, seno e tangente de um ângulo
cosseno = cos(angulo)
seno = sin(angulo)
tangente = tan(angulo)

print("O valor do cosseno {:.2f}°".format(cosseno))
print("O valor do seno {:.2f}°".format(seno))
print("O valor do tangente {:.2f}°".format(tangente))