distancia = float(input("Quantos Km o carro percorreu: "))
diasAlugados = float(input("Quantos dias o carro ficou alugado: "))

valorTotal = (distancia * 0.15) + (diasAlugados * 60)

print("O valor total a pagar é de: R${}".format(valorTotal))