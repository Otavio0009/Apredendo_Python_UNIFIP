sexo = input("Informe o seu sexo (M/F): ").upper().strip()[0]
while sexo not in "MF":
    sexo = input("Dados inválidos. Por favor, informe novamente o seu sexo entre (M/F): ").upper().strip()[0]
print(f"Sexo {sexo} registrado com sucesso!")