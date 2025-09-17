def textoMenu(txt):
  import cores
  print('==--==' * 10)
  print(f'{txt:^60}')
  print('==--==' * 10)
  print(f'{cores.amarelo}1{cores.semCor} - {cores.verde}Ver pessoas cadastradas{cores.semCor}')
  print(f'{cores.amarelo}2{cores.semCor} - {cores.verde}Cadastrar nova Pessoa{cores.semCor}')
  print(f'{cores.amarelo}3{cores.semCor} - {cores.verde}Sair do Sistema{cores.semCor}')
  print('==--==' * 10)

def mensagemSair():
  print('==--==' * 10)
  print(f'{"Até logo!":^60}')
  print('==--==' * 10)
