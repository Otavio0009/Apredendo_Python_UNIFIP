metros = float(input("Digite um valor em metros: "))

cm = metros * 100
mm = metros * 1000

print("O comprimentro {}m, em cm {:.2f} e mm {:.2f}".format(metros, cm, mm))