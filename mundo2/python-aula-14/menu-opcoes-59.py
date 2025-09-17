menu = 0
n1 = int(input("Digite um valor: "))
n2 = int(input("Digite outro valor: "))
while menu != 5:
  menu = int(input(('[1] somar\n[2] multiplicar\n[3] maior\n[4] novos números\n[5] sair do programa\nEscolha uma opção: ')))
  
  if menu == 1:
    print("A soma entre os números {} e {} é: {}".format(n1,n2,n1+n2))
  if menu == 2:
    print("A multiplicação entre os números {} e {} é: {}".format(n1,n2,n1*n2))
  if menu == 3:
    if n1 > n2:
      print("O primeiro número é o maior, o número é o: {}".format(n1))
    elif n2 > n1:
      print("O segundo número é o maior, o número é o: {}".format(n2))
    else:
      print("Os dois números são iguais")
  if menu == 4:
    n1 = int(input("Digite um valor: "))
    n2 = int(input("Digite outro valor: "))
