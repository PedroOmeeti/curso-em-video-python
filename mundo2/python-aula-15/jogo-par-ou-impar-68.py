from random import randint
computador = ''
jogador = ''
soma = 0
par = False
contador = 0
while True:
  valorJogador = int(input("Digite um número: "))
  valorComputador = randint(1, 10)
  jogador = str(input("Par ou Ímpar? [P/I]")).strip().upper()[0]
  soma = valorJogador + valorComputador
  if soma % 2 == 0:
    print(f"Você jogou {valorJogador} e o computador {valorComputador}. Total de {soma} DEU PAR!")
    par = True
  else:
    print(f"Você jogou {valorJogador} e o computador {valorComputador}. Total de {soma} DEU ÍMPAR!")
    par = False
  if jogador == "P":
    computador = "I"
    if par:
      print("Você venceu!")
      contador += 1
    else:
      print("Você perdeu!")
      break
  else:
    computador = "P"
    if par:
      print("Você perdeu!")
      break
    else:
      print("Você venceu!")
      contador += 1
print(f"GAME OVER! Você venceu {contador} vezes")
