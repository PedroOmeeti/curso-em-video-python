from datetime import date

print("=--=" * 6 + "Alistamento Militar" + "=--=" * 6)
nome = str(input("Digite o seu nome: "))
anoNascimento = int(input("Digite o ano do seu nascimento: "))
idade = date.today().year - anoNascimento
date
print("=--=" * 12)

if idade < 18:
  tempo = 18 - idade
  print("{}, ainda não chegou a hora de você se alistar.".format(nome))
  if tempo > 1:
    print("Faltam {} anos para você poder se alistar.".format(tempo))
  else:
    print("Falta {} ano para você poder se alistar".format(tempo))

elif idade == 18:
  print("{}, É hora de se alistar".format(nome))

else:
  tempo = idade - 18
  if tempo > 1:
    print("{}, ja passou da hora de você se alistar... Você está {} anos atrasado.".format(nome, tempo))
  else:
    print("{}, ja passou da hora de você se alistar... Você está {} ano atrasado.".format(nome, tempo))
