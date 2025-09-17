numeros = []

while True:
  num = int(input("Digite um valor inteiro aleatório: "))
  while True:
    if num in numeros:
      print("Esse valor ja existe")
      num = int(input("Digite um valor inteiro aleatório: "))
    else:
      numeros.append(num)
      break

  print(numeros)
  if str(input("Deseja continuar? [S/N]")).strip().upper()[0] == "N":
    break

numeros.sort()
for n in numeros:
  print(n, end= " ")
