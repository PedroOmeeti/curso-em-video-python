import cores

def verificaEntradas(func):
  try:
    resultado = func()
  except(ValueError, TypeError):
    print(f'{cores.vermelho}ERRO: por favor, digite um valor válido.{cores.semCor}')
    return None
  else:
    return resultado


def opc():
  return int(input(f'{cores.amarelo}Sua Opção: {cores.semCor}'))
  
