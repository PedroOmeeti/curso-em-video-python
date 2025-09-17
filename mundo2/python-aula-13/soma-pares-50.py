soma = 0
for i in range(1,7):
  valorDigitado = int(input("Digite um número: "))
  if valorDigitado % 2 == 0:
    soma = valorDigitado + soma
print("Total: {}".format(soma))