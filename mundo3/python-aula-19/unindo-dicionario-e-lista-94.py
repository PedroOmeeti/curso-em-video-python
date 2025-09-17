pessoas = []
dados_pessoa = {}
soma_idades = 0
while True:
  dados_pessoa.clear()
  dados_pessoa['nome'] = str(input("Nome: "))
  while True:
    dados_pessoa['sexo'] = str(input("Sexo [M/F]: ")).strip().upper()[0]
    if dados_pessoa['sexo'] in "MF":
      break
    print("ERRO: Por favor, digite M ou F.")

  dados_pessoa['idade'] = int(input("Idade: "))
  pessoas.append(dados_pessoa.copy())

  while True:
    continuar = str(input("Deseja continuar? [S/N] ")).strip().upper()[0]
    if continuar in "SN":
      break
    print("ERRO: Por  favor, digite apenas S ou N.")
  if continuar == "N":
    break
             
  print()

print()

print(f"Foram cadastradas {len(pessoas)} pessoas.")
for p in pessoas:
  soma_idades = soma_idades + p['idade']
media_idades = soma_idades / len(pessoas)
print(f"A média de idade é de {media_idades:.2f} anos.")
print("As mulheres cadastradas foram: ")
for p in pessoas:
  if p['sexo'] == 'F':
    print(f"- {p['nome']}")
print()
print("Lista das pessoas que estão acima da média:")
for p in pessoas:
  if p['idade'] > media_idades:
    for k,v in p.items():
      print(f"{k} = {v}")
    print()
print("=--=--= ENCERRADO =--=--=")
