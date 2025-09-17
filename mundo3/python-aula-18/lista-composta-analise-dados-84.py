pessoas = []
pessoas_com_maior_peso = []
pessoas_com_menor_peso = []
dado = []
resposta = ""
contador = 0
while resposta != "N":
    
  dado.append(str(input("Nome: ")))
  dado.append(float(input("Peso: ")))
  if contador == 0:
    menor_peso = dado[1]
    maior_peso = dado[1]
  
  if dado[1] == maior_peso:
    pessoas_com_maior_peso.append(dado[:])
  elif dado[1] > maior_peso:
    maior_peso = dado[1]
    pessoas_com_maior_peso.clear()
    pessoas_com_maior_peso.append(dado[:])

  if dado[1] == menor_peso:
    pessoas_com_menor_peso.append(dado[:])
  elif dado[1] < menor_peso:
    menor_peso = dado[1]
    pessoas_com_menor_peso.clear()
    pessoas_com_menor_peso.append(dado[:])

  pessoas.append(dado[:])
  dado.clear()
  contador +=1
  resposta = str(input("Deseja continuar? [S/N]")).split()[0].upper()
  
print(f"Ao todo, você cadastrou {len(pessoas)} pessoas.")
print(f"O maior peso foi de {maior_peso}kg. Peso de:", end=" ")
for p_maior_peso in pessoas_com_maior_peso:
  print(f"{p_maior_peso[0]}", end=" ")

print(f"\nO menor peso foi de {menor_peso}kg. Peso de:", end=" ")
for p_menor_peso in pessoas_com_menor_peso:
  print(f"{p_menor_peso[0]}", end=" ")
    