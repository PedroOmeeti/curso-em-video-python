d = float(input("Digite a distância da viagem em Km: "))
precoAte200km = 0.50

if d <= 200:
  print("O preço da viagem é: R$ {:.2f}".format(float(d * precoAte200km)))
else:
  print("O preço da viagem é: R$ {:.2f}".format(float(d * 0.45))) 