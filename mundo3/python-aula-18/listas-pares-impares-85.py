numeros = []
par = []
impar = []
for i in range(0,6):
  dado = int(input("Digite um número: "))
  if dado % 2 == 0:
    par.append(dado)
    
  else:
    impar.append(dado)

par.sort()
impar.sort()
numeros.append(par[:])
numeros.append(impar[:])
print(f"O números pares são {numeros[0]}")
print(f"O números impares são: {numeros[1]}")
print(numeros)

