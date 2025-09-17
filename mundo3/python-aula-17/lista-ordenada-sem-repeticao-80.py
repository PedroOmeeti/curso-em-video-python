lista_numeros = []
contador = 0
for i in range(0, 5):
  num = int(input("Digite um números: "))
  if contador < 1:
    lista_numeros.append(num)
    print(f"Número {num} adicionado ao final da lista...")
  if contador == 1 and num < max(lista_numeros):
    lista_numeros.insert(0, num)
    print(f"Número {num} adicionado na posição 0...")
  elif num > max(lista_numeros):
    lista_numeros.append(num)
    print(f"Número {num} adicionado ao final da lista...")
  elif num < min(lista_numeros):
    lista_numeros.insert(0, num)
    print(f"Número {num} adicionado na posição 0...")
  else:
    print(lista_numeros)
    if num < max(lista_numeros) and num > min(lista_numeros):
      j = 0
      while True:
        if num > lista_numeros[j] and num < lista_numeros[j+1]:
          lista_numeros.insert(j+1, num)
          print(f"Número {num} adicionado na posição {lista_numeros.index(num)}......")        
          break
        else:
          j += 1
  
  contador += 1
print(lista_numeros)