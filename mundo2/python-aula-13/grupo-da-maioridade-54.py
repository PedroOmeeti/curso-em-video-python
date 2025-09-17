from datetime import date
contador18 = 0
contadorMenos18 = 0

for i in range(1,8):
  if date.today().year - int(input("Digite o seu ano de nascimento: ")) >= 21:
    contador18 = contador18 + 1
  else:
    contadorMenos18 = contadorMenos18 + 1

print("{} são maiores de idade, e {} são menores de idade.".format(contador18, contadorMenos18))