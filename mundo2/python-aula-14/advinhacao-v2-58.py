from random import randint
import time
pensamentoComputador = 0
pensamentoJogador = 1
tentativas = 0

while pensamentoJogador != pensamentoComputador:
  pensamentoComputador = randint(1,10)
  pensamentoJogador = int(input("Tente advinhar o número que eu estou pensando de 1 a 10: "))
  print("Pensando...")
  time.sleep(0.5)
  if pensamentoJogador != pensamentoComputador:
    print("Você errou, o número que eu pensei era: {}".format(pensamentoComputador))
    tentativas += 1
  else:
    print("Você conseguiu adivinhar o número que eu estava pensando, PARABÉNS!!!!!!! Você so precisou de {} tentativas para acertar!".format(tentativas+1))
