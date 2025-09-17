from random import randint

numeros = []

def sorteia(lista):
  for i in range(0,5):
    lista.append(randint(0,20))
  print(f"Os números sorteados foram {lista}")


def somaPar():
  sorteia(numeros)
  soma = 0
  for n in numeros:
    if n % 2 == 0:
      soma = soma + n
  print(f"A soma dos números pares é de {soma} ")

somaPar()