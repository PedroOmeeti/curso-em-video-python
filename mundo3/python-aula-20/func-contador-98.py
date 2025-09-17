from time import sleep

def contador(inicio,fim,passo):
  print("Contagem de 1 a 10 de 1 em 1:")
  for i in range(1,11):
    print(i, end=" ", flush=True)
    sleep(0.5)
  print("FIM")
  print()
  print("Contagem de 10 até 0 de 2 em 2:")
  for j in range(10, -1, -2):
    print(j, end=" ", flush=True)
    sleep(0.5)
    
  print("FIM")
  print()
  print("Agora é sua vez de personalizar a contagem!")
  inicio = int(input("Início: "))
  fim = int(input("Fim: "))
  passo = int(input("Passo: "))
  if passo == 0:
    passo = 1
  if inicio > fim:
    if passo > 0:
      passo = passo - (passo*2)
    if passo == 0:
      passo = -1
    for k in range(inicio, fim-1, passo):
      print(k,end=" ", flush=True)
      sleep(0.5)

    print("FIM!")
  else: 
    print()
    for k in range(inicio, fim+1, passo):
      print(k,end=" ", flush=True)
      sleep(0.5)

    print("FIM!")
contador(1,10,1)

