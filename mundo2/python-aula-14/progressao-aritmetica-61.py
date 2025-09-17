 # decimo = primeiroTermo + (10 - 1) * r
# for i in range(primeiroTermo, decimo + r, r):
#   print('{} '.format(i), end='')

primeiroTermo = int(input("Digite o primeiro termo da sua PA: "))
r = int(input("Digite a razão da sua PA: "))
quantidade = 0
quantidadeTermos = 1
decimo = primeiroTermo + (10 - 1) * r
# while int(input("Quer ver mais alguns termos? Se sim, digite 1, se não, digite 0: ")) != 0:
print(primeiroTermo)
while primeiroTermo < decimo + r:
  quantidadeTermos = quantidadeTermos + 1
  if primeiroTermo == decimo:
    quantidade = int(input("Quantos termos você quer mostrar a mais?: "))
    if quantidade != 0:
      decimo = primeiroTermo + (quantidade) * r
      primeiroTermo = primeiroTermo + r
      print(primeiroTermo)
    elif quantidade == 0:
      print("Progressão finalizada com {} termos mostrados".format(quantidadeTermos - 1))
      break
  elif primeiroTermo < decimo: 
    primeiroTermo = primeiroTermo + r
    print(primeiroTermo)