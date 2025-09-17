print("=--=" * 5 + "Gerenciador de pagamentos 2000" + "=--=" * 5)
# print('{:=^40}'.format("Gerenciador de pagamentos 2000"))
preco = 4000
print("O seu produto tem o preço de R${:.2f} . Aqui estão as formas de pagamento:".format(preco))

print(" 1 - À vista dinheiro/cheque - 10% de desconto")
print(" 2 - À vista no cartão - 5% de desconto")
print(" 3 - Em até 2x no cartão - preço normal")
print(" 4 - Em 3x ou mais no cartão - 20% de juros")
escolha = int(input("Escolha uma opção: "))

if escolha == 1:
  valorTotal = preco - (preco * (10/100))
  print("O valor do seu produto com o desconto de 10% é de: R${}".format(valorTotal))

elif escolha == 2:
  valorTotal = preco - (preco * (5/100))
  print("O valor do seu produto com o desconto de 5% é de: {}".format(valorTotal))

elif escolha == 3:
  valorMensal = preco / 2
  valorTotal = preco
  print("O valor total do seu produto é de: {}. O valor a ser pago mensalmente no periodo de 2 (DOIS) meses é de: {}".format(valorTotal, valorMensal))

elif escolha == 4:
  qtdParcelas = int(input("Digite 0 para parcelar em 3x ou digite 1 para escolha da quantidade de parcelas: "))
  if qtdParcelas == 0:
    qtdParcelas = 3
  elif qtdParcelas == 1:
    qtdParcelas = int(input("Digite a quantidade de parcelas desejada: "))
    if qtdParcelas < 3:
      print("Erro")
      exit() 
  else:
    print("Escolha errada!")
  
  valorTotal = preco + (preco * (20/100))
  valorMensal = valorTotal / qtdParcelas

  print("O valor total do seu produto com 20% de juros é de: R${}. O valor a ser pago mensalmente no periodo de {} meses é de: R${:.2f}".format(valorTotal, qtdParcelas,valorMensal))