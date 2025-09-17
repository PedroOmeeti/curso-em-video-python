from random import randint
from time import sleep

jogos = ["Primeiro", "Segundo", "Terceiro", "Quarto", "Quinto"]
print("=--=" * 10)
contador = 0
quantidade_jogos = int(input("Quantos jogos você quer que eu sorteie? "))

for i in range(0,quantidade_jogos):
  sleep(1)
  print(f"\n{jogos[i]} JOGO")
  listaJogos = []
  while True:
    num = randint(1,60)
    if num not in listaJogos:
      listaJogos.append(num)
    if len(listaJogos) == 6:
      break
  listaJogos.sort()
  print(listaJogos)
  print()
  print("=--=" * 10)