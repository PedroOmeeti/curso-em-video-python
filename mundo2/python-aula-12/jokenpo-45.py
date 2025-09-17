import random

escolhaPessoa = int(input("1 - Pedra\n2 - Papel\n3 - Tesoura\nEscolha um movimento de jôkenpo: "))
movimentos = ["Pedra", "Papel", "Tesoura"]
movimentoPessoa = movimentos[escolhaPessoa-1]
movimentoComputador = random.choice(movimentos)
print("O jogador escolheu: {} e o computador escolheu: {}".format(movimentoPessoa, movimentoComputador))

if movimentoComputador == movimentoPessoa:
  print("Empate")
elif movimentoPessoa == "Pedra" and movimentoComputador == "Tesoura" or movimentoPessoa == "Papel" and movimentoComputador == "Pedra" or movimentoPessoa == "Tesoura" and movimentoComputador == "Papel":
  print("O jogador ganhou o jogo")
else:
  print("O computador ganhou o jogo")