jogadores = []
dados_jogador = {}
gols = []
while True:
  dados_jogador['nome'] = str(input("Nome do Jogador: "))
  partidas_jogadas = int(input(f"Quantas partidas {dados_jogador['nome']} jogou? "))

  for i in range(0, partidas_jogadas):
    gols.append(int(input(f"Quantos gols na partida {i+1}? ")))
    dados_jogador['gols'] = gols[:]
  dados_jogador['total'] = sum(gols)
  jogadores.append(dados_jogador.copy())
  gols.clear()
  if str(input("Deseja continuar? [S/N] ")).strip().upper()[0] == "N":
    break
  print()
print()
# print(dados_jogador) {'nome': 'Pedro', 'gols': [2, 1, 0, 0, 3], 'total': 6}

# ==-==-====-==-== REFERENTE AO DESAFIO 93 ==-==-====-==-==
# for k,v in dados_jogador.items():
#   print(f"O campo {k} tem o valor {v}.")
# print()
# print(f"O jogador {dados_jogador['nome']} jogou {partidas_jogadas} partidas.")
# for j in range(0, partidas_jogadas):
#   print(f"=> Na partida {j+1}, fez {dados_jogador['gols'][j]} gols.")
# print(f"Foi um total de {daodos_jogador['total']}.")
# ==-==-====-==-====-==-====-==-====-==-====-==-====-==-====-==-==

# print(jogadores) [{'nome': 'Joelson', 'gols': [3, 2], 'total': 5}, {'nome': 'Pedrão', 'gols': [2, 0, 4], 'total': 6}, {'nome': 'Wesley', 'gols': [0, 0, 0, 0], 'total': 0}]
print(f"{'cod'} {'nome':<12} {'gols':<15} {'total'}")
print("==-==-====-==-====-==-====-==-====-==-====-==-====-==-==")
for i, j in enumerate(jogadores):
  print(f"{i:>3} {j['nome']:<12} {str(j['gols']):<15} {j['total']}")

while True:
  resposta = int(input("Mostrar dados de qual jogador? "))
  if resposta == "999":
    break
  else: 
    print(f"-- LEVANTAMENTO DO JOGADOR {jogadores[resposta]['nome']}")
    for j in range(0, len(jogadores[resposta]['gols'])):
      print(f"No jogo {j+1} fez {jogadores[resposta]['gols'][j]}")