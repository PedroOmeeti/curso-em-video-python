print("=--=" * 4 + "Caixa eletrônico 2000" + "=--=" * 4)
valor_para_sacar = 0
nota50 = 0
nota20 = 0
nota10 = 0
nota1 = 0
quantidade = 0

cedulas = [50, 20, 10, 1]

valor_para_sacar = int(input("Digite um valor para sacar: "))
while True:
  if valor_para_sacar >= cedulas[0]:
    quantidade = valor_para_sacar % cedulas[0]
    nota50 = (valor_para_sacar - quantidade) / cedulas[0]
    valor_para_sacar = quantidade

  elif valor_para_sacar >= cedulas[1]:
    quantidade = valor_para_sacar % cedulas[1]
    nota20 = (valor_para_sacar - quantidade) / cedulas[1]
    valor_para_sacar = quantidade

  elif valor_para_sacar >= cedulas[2]:
    quantidade = valor_para_sacar % cedulas[2]
    nota10 = (valor_para_sacar - quantidade) / cedulas[2]
    valor_para_sacar = quantidade
    
  elif valor_para_sacar >= cedulas[3]:
    quantidade = valor_para_sacar % cedulas[3]
    nota1 = (valor_para_sacar - quantidade) / cedulas[3]
    valor_para_sacar = quantidade
      
  else:
    break

print(f"Total de {nota50:.0f} cédulas de $50")
print(f"Total de {nota20:.0f} cédulas de $20")
print(f"Total de {nota10:.0f} cédulas de $10")
print(f"Total de {nota1:.0f} cédulas de $1")