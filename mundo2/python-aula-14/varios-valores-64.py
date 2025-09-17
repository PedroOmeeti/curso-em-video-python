n = 0
listaNum = []
n = int(input("Digite um número: "))
while n != 999:
  listaNum.append(n)
  n = int(input("Digite um número: "))
  
print("A soma dos números digitados é de: {}".format(sum(listaNum)))
print("A quantidade de números digitados é de: {}".format(len(listaNum)))