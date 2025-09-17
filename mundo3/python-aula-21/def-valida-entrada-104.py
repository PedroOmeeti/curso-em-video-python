def leiaInt(texto):
  return input(texto)

while True:
  n = leiaInt('Digite um n: ')
  if n.isnumeric():
    break
  else:
    print("ERRO! Digite um número inteiro")
