v = int(input("Digite a velocidade de um carro: "))

if v >= 80:
  print("Você foi multado em R$ {:.2f}".format(float(v*7)))
else: 
  print("Diriga com segurança!")