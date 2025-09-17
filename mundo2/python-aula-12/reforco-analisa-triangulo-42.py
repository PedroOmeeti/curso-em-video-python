r1 = float(input("Digite um comprimento de reta: "))
r2 = float(input("Digite outro comprimento de reta: "))
r3 = float(input("Digite outro comprimento de reta: "))

if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
  print("Um triângulo pode ser formado.")
  if r1 == r2 == r3:
    print("É um triângulo equilátero")
  elif r1 == r2 or r1 == r3 or r2 == r3:
    print("É um triângulo Isósceles")
  else:
    print("É um triângulo Escaleno")
else: 
  print("Não pode ser formado um triângulo.")