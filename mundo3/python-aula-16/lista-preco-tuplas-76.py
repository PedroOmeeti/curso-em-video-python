produtos = ("Desodorante", 15.46, "Coca-Cola", 12.99, "Cheetos", 18.30, "Barra de Chocolate Alpino", 12.49)
i1 = 0
i2 = 1
contador = 1
while contador <= len(produtos) / 2:
  print(f"{produtos[i1]:.<30} R$ {produtos[i2]:6.2f}")
  i1 += 2
  i2 += 2
  contador += 1