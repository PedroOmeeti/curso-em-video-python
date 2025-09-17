def arquivoExiste(nome):
  try:
    arq = open(nome, 'rt')
    arq.close()
  except FileNotFoundError:
    return False
  else:
    return True
  
def criaArquivo(nome):
  try:
    arq = open(nome, 'wt+')
  except:
    print('Não foi possível criar o arquivo!')
  else:
    print(f'Arquivo {nome} criado com sucesso!')

def lerArquivo(nome):
  try:
    arq = open(nome, 'rt')
  except:
    print('Erro ao ler o arquivo {nome}')
  else:
    print('==--==' * 10)
    print(f'{"PESSOAS CADASTRADAS":^60}')
    print('==--==' * 10)
    print(arq.read())
  finally:
    arq.close()
  
def cadastrar(arq, nome='desconhecido', idade=0):
  try:
    a = open(arq, 'at')
  except:
    print('Houve um erro na abertura do arquivo!')
  else:
    try:
      a.write(f'{nome:<30} {idade:>3} anos\n')
    except:
      print('Houve um erro na hora de escrever os dados!')
    else:
      print('Dados Cadastrados')