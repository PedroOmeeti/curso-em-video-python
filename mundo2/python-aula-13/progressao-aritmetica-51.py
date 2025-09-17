primeiroTermo = int(input("Digite o primeiro termo da sua PA: "))
r = int(input("Digite a razão da sua PA: "))
print("A razão aritmética é: [",end = " ")
for i in range(primeiroTermo, 10):
  print("{}".format(primeiroTermo), end = " ")
  primeiroTermo = primeiroTermo + r
print("]")

# decimo = primeiroTermo + (10 - 1) * r
# for i in range(primeiroTermo, decimo + r, r):
#   print('{} '.format(i), end='')  OUTRA FORMA DE FAZER


