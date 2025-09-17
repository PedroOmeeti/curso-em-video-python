soma = 0
contador = 0
for i in range(0,501,3):
  if i % 2 == 1:
    print(i)
    soma = soma + i
    contador = contador + 1
print(soma)
print(contador)