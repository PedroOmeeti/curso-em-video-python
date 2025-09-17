precoProduto = float(input("Digite o valor do produto: "))

desconto = precoProduto - (precoProduto*0.05)
print("O valor do produto com desconto é de: {:.2f}R$".format(desconto))