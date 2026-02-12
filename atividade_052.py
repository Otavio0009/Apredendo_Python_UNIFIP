num = int(input("Digite um número: "))
tot = 0

for x in range(1, num + 1):
    if num % x == 0:
        print("\033[33m", end="")
        tot += 1

    else:
        print("\033[31m", end="")
        print(f"{x}", end=" ")
print(f"\n\33[mO número {num} foi divisivel {tot} vezes")
if tot == 2:
    print("É por isso que ele é primo")

else:
    print("É por isso que ele não é primo!")