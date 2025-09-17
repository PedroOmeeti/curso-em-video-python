def leiaInt(texto):
  while True:
    try:
      valor = int(input(texto))
    except KeyboardInterrupt:
      print('\033[31mO usuário preferiu não informar esse número!\033[0m')
      valor = 0
      break
    except ValueError:
      print(f'\033[31mERRO: por favor, digite um número inteiro válido.\033[0m')
    else:
      break
  return valor


def leiaReal(texto):
  while True:
    try:
      valor = float(input(texto))
    except KeyboardInterrupt:
      print('\033[31mO usuário preferiu não informar esse número!\033[0m')
      valor = 0
      break
    except (ValueError, TypeError):
      print(f'\033[31mERRO: por favor, digite um número real válido.\033[0m')
    else:
      break
  return float(valor)

nInteiro = leiaInt('Digite um número inteiro: ')
nReal = leiaReal('Digite um número real: ')

print(f"O valor inteiro digitado foi {nInteiro} e o real foi {nReal}")

