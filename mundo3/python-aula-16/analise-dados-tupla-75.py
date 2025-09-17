contador = 0
numPares = []
pos3 = 0
tupla_dados = (
          int(input("Digite um valor de 1 a 10: ")), 
          int(input("Digite outro valor de 1 a 10: ")), 
          int(input("Digite outro valor de 1 a 10: ")), 
          int(input("Digite outro valor de 1 a 10: "))
        )

print(tupla_dados)

for pos, dados in enumerate(tupla_dados):
  if dados == 9:
    contador += 1
  if dados == 3:
    pos3 = pos+1
  if dados % 2 == 0:
    numPares.append(dados)

print(f"O número 9 apareceu {contador} vezes")
if pos3 != 0:
  print(f"O número 3 está na posição {pos3}")
print(f"O números pares foram: {numPares}")
