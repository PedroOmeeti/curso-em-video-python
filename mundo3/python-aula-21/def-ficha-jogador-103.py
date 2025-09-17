def ficha(nome, gols=0):
  return f"O jogador {nome} fez {gols} gol(s) no campeonato."

nome_jogador = str(input("Nome do Jogador: "))
qtd_gols = str(input("Número de Gols: "))
if qtd_gols.isnumeric():
  int(qtd_gols)
else:
  qtd_gols = 0
if nome_jogador.strip() == '':
  print(ficha("<desconhecido>",qtd_gols))
else:
  print(ficha(nome_jogador, qtd_gols))

