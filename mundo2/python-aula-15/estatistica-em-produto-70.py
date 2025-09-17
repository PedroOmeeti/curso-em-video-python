nomeProduto = ''
nomeProdutoBarato = ''
precoProduto = 0
produtoBarato = 0
temporario = 0
listaProdutos = []
listaPrecos = []
contador = 0
exec = 0
resposta = ''

print("=--=" * 6)
while True:
  if exec <= 2:
    temporario = precoProduto
  else:
    if precoProduto <= temporario:
      temporario = precoProduto

  nomeProduto = str(input("Digite o nome do produto: "))
  precoProduto = float(input("Digite o preço do produto: ")) 

  if precoProduto <= temporario: 
    nomeProdutoBarato = nomeProduto
    produtoBarato = precoProduto
    
  if precoProduto > 1000:
    contador += 1
  listaProdutos.append(nomeProduto)
  listaPrecos.append(precoProduto)
  resposta = str(input("Deseja continuar? [S/N]: ")).strip().upper()[0]
  if resposta == "S":
    exec += 1
  elif resposta == "N":
    break
  else:
    resposta = str(input("Deseja continuar? [S/N]: ")).strip().upper()[0]
  print("=--=" * 6)

print("----------PROGRAMA FINALIZADO----------")
print(f"O total da compra foi R${sum(listaPrecos):.2f}")
print(f"Tem {contador} produtos custando mais de R$1000.00")
print(f"O produto mais barato foi {nomeProdutoBarato} que custa R${produtoBarato:.2f}")
