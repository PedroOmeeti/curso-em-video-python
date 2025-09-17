from datetime import date

print("=--=" * 6 + "Classificando Atletas" + "=--=" * 6)
anoNascimento = int(input("Digite o seu ano de nascimento: "))
idade = date.today().year - anoNascimento

if idade <= 9:
  print("MIRIM")
elif idade <= 14:
  print("INFANTIL")
elif idade <= 19:
  print("JUNIOR")
elif idade <= 25:
  print("SÊNIOR")
else:
  print("MASTER")
