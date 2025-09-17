import cores

def cadPessoa():
  try:
    nome = str(input('Nome: '))
    idade = int(input('Idade: '))
    
  except(ValueError, TypeError):
    print(f'{cores.vermelho}ERRO: Digite um valor válido.{cores.semCor}')
  else:
    print('Cadastro realizado com sucesso.')
    return nome, idade