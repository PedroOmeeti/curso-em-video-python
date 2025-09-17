from datetime import datetime

usuario = {}

usuario['Nome'] = str(input("Nome: "))
ano_nascimento = int(input("Ano de Nascimento: "))
usuario['Idade'] = datetime.now().year - ano_nascimento
usuario['CTPS'] = int(input("Carteira de Trabalho: (0 se não tiver)"))
print()
if usuario['CTPS'] == 0:
  for k, v in usuario.items():
    print(f"{k} tem o valor {v}")
else:
  usuario['Contratação'] = int(input("Ano de contratação: "))
  usuario['Salário'] = float(input("Salário: R$ "))
  tempo_contribuicao = (datetime.now().year - usuario['Contratação'])
  if tempo_contribuicao < 35:
    usuario['Aposentadoria'] = usuario['Idade'] + (35-tempo_contribuicao)
  else:
    usuario['Aposentadoria'] = "Aposentado"
  for k, v in usuario.items():
    print(f"{k} tem o valor {v}")
  # print(usuario['Idade'])
  # print(idade_aposentadoria)