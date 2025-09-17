n = int(input("Digite um número para a Sequência de Fibonacci: "))

nTemporario = 0
menor = 0
maior = 1
contador = 1

while contador <= n:
  nTemporario = menor
  print(menor)
  menor = maior
  maior = nTemporario + menor
  contador += 1
