def leiaDinheiro(txt):
  valido = False
  while not valido:
    dado = str(input(txt)).replace(',', '.').strip()
    if dado.isalpha() or dado == '':
      print(f'\033[0;31mERRO: \"{dado}\" é um preço inválido!\033[m]')
    else:
      valido = True
      return float(dado)
