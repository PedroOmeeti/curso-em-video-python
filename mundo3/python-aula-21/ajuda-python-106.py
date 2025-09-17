def meAjuda(fnc):
  from time import sleep
  sleep(0.5)
  escreva(f"Acessando o manual do comando '{fnc}'", "\033[34m", "\033[0m")
  sleep(1)
  print('\033[107m')
  help(fnc)
  print('\033[0m')
  
def escreva(txt, cor_inicio, cor_final):
  tmn = len(txt) + 4
  print(f"{cor_inicio}~{cor_final}"* tmn, flush=True)
  print(f"{cor_inicio}{txt:^{tmn}}{cor_final}", flush=True)
  print(f"{cor_inicio}~{cor_final}"* tmn, flush=True)


escreva('SISTEMA DE AJUDA PYTHON 8000', '\033[32m', '\033[0m')
while True:
  func = str(input("Digite o nome de uma Função ou de uma Biblioteca > ")).lower().strip()
  if func != "fim":
    meAjuda(func)
  else:
    escreva('Até logo', '\033[33m', '\033[0m')
    break