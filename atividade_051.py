primeiro_termo = int(input("Primeiro termo da PA: "))
razao = int(input("Qual é a razão da PA: "))

decimo = primeiro_termo + (10-1) * razao

for x in range(primeiro_termo, decimo + razao, razao):
    print(f"{x}", end=", ")
print("FIM")