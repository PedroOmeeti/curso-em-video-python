matriz = []
dados = []
pares = []
soma_pares = 0
soma_terceira_coluna = 0
for i in range(0,3):
  dados.clear()
  for j in range(0,3):
    dado = int(input(f"Digite um valor para [{i},{j}]: "))
    dados.append(dado)
  matriz.append(dados[:])
print()
for c in range(0,3):
  for k in range(0,3):
    print(f"[{matriz[c][k]:^5}]", end="") 
    if matriz[c][k] % 2 == 0:
      soma_pares = soma_pares + matriz[c][k]
    if k == 2:
      soma_terceira_coluna = soma_terceira_coluna + matriz[c][k]
  print()

print(f"\nA soma dos valores pares é {soma_pares}.")
print(f"A soma dos valores da terceira coluna é {soma_terceira_coluna}.")
print(f"O maior valor da segunda linha é {max(matriz[1])}.")