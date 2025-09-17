num = int(input("Digite um número para saber se ele é primo ou não: "))
tot = 0
for c in range(1, num + 1):
  if num % c == 0:
    print('\033[33m', end='')
    tot += 1
  else:
    print('\033[31m', end='')
  print('{} '.format(c), end='')
print("O número {} foi divisível {} vezes".format(num, tot))
if tot > 2:
  print("Não é primo")
else:
  print("É primo")



