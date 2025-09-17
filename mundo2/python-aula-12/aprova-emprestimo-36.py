import time
print("-=-=" * 6)
print("Programa para aprovação de empréstimo para a compra de uma casa.")
print("-=-=" * 6)
valorCasa = float(input("Digite o valor da casa: "))
print("-=-=" * 6)
salario = float(input("Digite o seu salário: "))
print("-=-=" * 6)
anosPagar = int(input("Digite em quantos anos você deseja pagar: "))
print("-=-=" * 6)
print("Calculando...")
time.sleep(3)

prestacaoMensal = valorCasa / (anosPagar * 12) 
print("\n")

if prestacaoMensal > salario * (30 / 100):
  print("xxxxxxxxxxx NÃO É POSSÍVEL FAZER O EMPRÉSTIMO xxxxxxxxxxx")
  print("=--=" * 10)
  print("O valor das prestações mensais seriam de: R${:.2f} e isso excede 30% do valor do seu salário mensal".format
  (prestacaoMensal))
  print("O valor por ano é de: R${:.2f}".format(valorCasa / anosPagar))
  print("=--=" * 10)
else:
  print("=--=" * 6 + "APROVADO" + "=--=" * 6)
  print("O valor das prestações mensais é de: R${:.2f}".format
  (prestacaoMensal))
  print("O valor por ano é de: R${:.2f}".format(valorCasa / anosPagar))
  print("=--=" * 10)

