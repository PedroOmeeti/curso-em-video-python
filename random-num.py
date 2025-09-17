from random import randint

escolhido = int(input("Digite um número aleatório entre 1 e 10: "))
aleatorio = randint(1,10)
acertou = 0
while acertou != 1:
  print(aleatorio)
  if escolhido != aleatorio:
    print("Escolha errada, o número escolhido foi: {} e o número aleatório foi: {}".format(escolhido,aleatorio))
    escolhido = int(input("Digite um número aleatório entre 1 e 10: "))
  else:
    print("Você acertou, o número aleatório era: {}".format(aleatorio))
    acertou = 1
    break
  aleatorio = randint(1,10)
  print("=======================================")