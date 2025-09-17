sexo = ''
sexoLista = []
idade = 0
idadeLista = []
resposta = ''
contIdadeMaior18 = 0
contIdadeMulherMenor18 = 0
contHomens = 0

while True:
  idade = int(input("Digite a idade da pessoa: "))
  idadeLista.append(idade)
  if idade > 18:
    contIdadeMaior18 += 1
  sexo = str(input("Digite o sexo da pessoa [M/F]:")).strip().upper()[0]
  sexoLista.append(sexo)
  if sexo == "M":
    contHomens += 1
  elif sexo == "F" and idade < 20:
    contIdadeMulherMenor18 += 1
  
  if str(input("Deseja continuar? [S/N]")).strip().upper()[0] == "N":
    break

print("Os dados cadastrador foram: ")
for i in range(0, len(sexoLista)):
  print("=--=" * 6)
  print(f"{idadeLista[i]} - {sexoLista[i]}")

print("=--=" * 6)
print(f"A quantidade de pessoas com mais de 18 anos cadastradas foram {contIdadeMaior18}")
print(f"A quantidade de homens cadastrados foram {contHomens}")
print(f"A quantidade de mulheres menores de 20 anos foram de {contIdadeMulherMenor18}")
    