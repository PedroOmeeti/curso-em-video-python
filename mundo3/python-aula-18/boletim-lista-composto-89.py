# [["Pedro", 10, [10, 10]]]
dados_alunos = []
notas = []
boletim = []
resposta = ""

while True:
  nome = str(input("Nome: "))
  nota1 = float(input("Nota 1: "))
  nota2 = float(input("Nota 2: "))
  boletim.append(nome)
  media = (nota1 + nota2) / 2
  boletim.append(media)
  notas.append(nota1)
  notas.append(nota2)
  boletim.append(notas[:])
  dados_alunos.append(boletim[:])
  boletim.clear()
  notas.clear()
  print()

  if str(input("Deseja continuar? [S/N]: ")).strip()[0].upper() == "N":
    break

print(f"{'ID':<3} {'Nome':<10} {'Média':<4}")
for pos, b in enumerate(dados_alunos):
  print(f"{pos:<3} {b[0]:<10} {b[1]:<4}")

while True:
  resposta = int(input("Mostrar notas de qual aluno? (999 interrompe): "))
  if resposta == 999:
    break
  print(f"As notas de {dados_alunos[resposta][0]} são {dados_alunos[resposta][2]}")
  