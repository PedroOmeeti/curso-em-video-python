n = 0
while True:
  print("=--=" * 10)
  n = int(input("Quer ver a tabuada de qual valor? "))
  print("=--=" * 10)
  if n > 0:
    for i in range(1,11):
      print(f"{n} x {i:2} = {n*i}")
  else:
    break
print("PROGRAMA ENCERRADO!!!!!")