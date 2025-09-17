n = 0
cont = 0
soma = 0

while True:
  n = int(input("Digite um número (999 para parar): "))
  if n != 999:
    soma += n
    cont += 1
  else:
    break

print(f"Ao todo foram digitados {cont} números e a soma deles é {soma}")