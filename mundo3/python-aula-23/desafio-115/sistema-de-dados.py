from arquivo import criaArquivo, arquivoExiste, lerArquivo, cadastrar
from cadPessoa import cadPessoa
import cores
import entradas
from listarPessoas import listarPessoas
from textoMenu import textoMenu, mensagemSair
from time import sleep

arq = 'dados.txt'

if not arquivoExiste(arq):
  criaArquivo(arq)

while True:
  textoMenu('MENU PRINCIPAL')
  sair = False
  while True:
    # opc = int(input(f'{cores.amarelo}Sua Opção: {cores.semCor}'))
    escolha = entradas.verificaEntradas(entradas.opc)
    if escolha == None:
      sair = False
    elif escolha == 1:
      lerArquivo(arq)
      break
    elif escolha == 2:
      dados = entradas.verificaEntradas(cadPessoa)
      try:
        cadastrar(arq, dados[0], dados[1])
      except:
        break
    elif escolha == 3:
      mensagemSair()
      sair = True
      break
    else:
      print(f'{cores.vermelho}ERRO: por favor, digite uma opção válida!{cores.semCor}')
      break

  if sair:
    break
      


