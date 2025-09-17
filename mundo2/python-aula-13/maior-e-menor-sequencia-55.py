pesos = []
for i in range(1,6):
  pesos.append(float(input("Digite o seu peso: ")))
  print(pesos)
  
pesos_ordenados = sorted(pesos)
print("O menor peso digitado é {}kg e o maior peso é {}kg".format(pesos_ordenados[0], pesos_ordenados[len(pesos_ordenados)-1]))
