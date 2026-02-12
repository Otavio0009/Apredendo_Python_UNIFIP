# Fatiamento de str.
# frase = "Otávio"
'''A frase Otávio ocupa 1 espaço da memória. Onde é dividido em micros espaços,
essa frase ocupa 5 micros espaços, ficando assim [O], [t], [á], [v], [i] e [o], o primeiro espaço tem
com vetor 0 e o último 5. Todas str são separadas p0r vetores que são "micros espaços", que iniciam
do 0 e vai até x vetores. Para identificar o vetor usa []: frase[x]. Pode ser qualquer número que representa
um determinado vetor dentro da variável str. Também pode escolher até onde vai ser nessesario olhar
a quantidade de vetores, por exemplo, frase[x:x], inicia num determinado vetor escolhido e vai até um número antés
do vetor escolhido, já quando colocando [:x], vai imprimir a penas o que vem antes do vetor x, colocando [x:],
vai imprimir todos os números depois do vetor x. Quando colocar números negativos, os números serão impressos de
maneira inversa, e colocando [-x:-1], vai imprimir do menor número até o maior que é o -1. Quando colocado assim
[x:y:z], está indo de um vetor x até o vetor y pulando z números. Colocando [::x] vai comesar do vetor 0 até o último
pulando x vezes. Caso você determine o vetor inicial [x::y] ele vai começar do x e vai pular y vezes.
'''
frase = 'Curso em Video Python'
print(frase[9])
print(frase[9:18])
print(frase[:9])
print(frase[9:])
print(frase[-18])
print(frase[-18:-1])
print(frase[9:18:3])
print(frase[::9])
print(frase[9::3])

# Análise de str
# Para analisar uma str usa-se a função len(frase), que vai mostra a quantidade de caracteres dentro da variavel
print(len(frase))
'''Tem como analisar a quantidade de letras repetidas dentro de uma variavel, usando a função count, essa função conta
tanto letras maiúsculas quanto maiúsculas, vai depender de como você colocar dentro do print,
tem a opção de contar a quantidade de str repetidas já usando fatiamento'''
print(frase.count("o"))
print(frase.count("o",0,18))

'''A função find vai mostrar a quanta de vezes um ou mais letras foi encontrado dentro de uma str e vai dizer
em que momento iniciou uma ou mais letras ou até frases. Quando colocar uma letra ou fraze dentro do find que não
esteja dentro da variável vai aparecer -1'''
print(frase.find("o"))
print(frase.rfind("o"))

# Usando o indicador in vai dizer se a frase está dentro da variável ou não
print("Curso" in  frase)
print("Android" in frase)

# Transformação
# A função replace é um metodo de modificação de str, onde troca algo que já tem na str por outra que não tem
print(frase.replace("Python", "Android"))

# A função upper vai deixar todas as letras da frase ficarem maiúsculas
print(frase.upper())

# A função lower vai deixar todas as letras da frase com letras minúsculas
print(frase.lower())

# A função capitalize deixa apenas o primeiro carácter maiúsculo
print(frase.capitalize())

'''A função title analisa a quantidade de frase que tem dentro da srt e vai deixar cada inicio de palavra com letra
maiúscula'''
print(frase.title())

frase2 = "   Aprende Python  "

# A função strip remove apenas os espaços com indesejados, inúteis ou de teste
print(frase2.strip())

# A função rstrip faz algo parecido com strip, sendo que a diferença é que ele remove apenas os espaços da direita
print(frase2.rstrip())

# A função lstrip é o inverso do rstrip, remove os espaços da esquerda
print(frase2.lstrip())

# Divisão
# A funçao split cria divisões entre os espaços
print(frase.split())

# Junção
# A função join junta a str separadas, também pode juntar usando símbolos
print("-".join(frase))

'''ex:'''
frase3 = "  imperador do múndo       "
print(len(frase3))
print(frase3[8])
print(frase3[8:16])
print(frase3[:8])
print(frase3[8:])
print(frase3[::8])
print(frase3.split())
print(frase3.count("o"))
print(frase3.count("o",0,18))
print(frase3.strip())
print(frase3.rstrip())
print(frase3.lstrip())
frase4 = ("imperador do múndo")
print(frase4.capitalize())
print(frase3.title())
print(frase3.upper())
print(frase3.lower())
print(frase4.replace("imperador", "Rei"))
print("*".join(frase4))
print(frase3.find("múndo"))
print("Python" in frase3)
print("do" in frase3)
frase4.replace("imperador", "Rei")
print(frase4)
frase4 = frase4.replace("imperador", "Rei")
print(frase4)