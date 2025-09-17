n1 = int(input("Digite um número inteiro: "))
n2 = int(input("Digite outro número inteiro: "))
n3 = int(input("Digite outro número inteiro: "))

if n1 > n2 and n1 > n3:
  print("o maior valor é: {}".format(n1))
elif n2 > n1 and n2 > n3:
  print("o maior valor é: {}".format(n2))
elif n3 > n1 and n3 > n2:
  print("o maior valor é: {}".format(n3))

if n1 < n2 and n1 < n3:
  print("o menor valor é: {}".format(n1))
elif n2 < n1 and n2 < n3:
  print("o menor valor é: {}".format(n2))
elif n3 < n1 and n3 < n2:
  print("o menor valor é: {}".format(n3))