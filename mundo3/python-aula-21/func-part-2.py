def somar(a=0, b=0, c=0):
  """
  -> Faz a soma de três valores e mostrar o resultado na tela.
  :param a: o primeiro vlaor
  :param b: o segundo valor
  :param c: o terceiro valor
  Função criada por Pedro Henrique. Github: PedroOmeeti.
  """
  s = a + b + c
  print(f'A soma vale {s}', end='')

somar(b=4, c=2)

# help(somar)

def sla(b):
  global n1 # Agora o programa não vai criar uma nova variavel *n1*
  n1 = 3
  b += 4
  print(f"N1 dentro vale {n1}")
  print(f"b vale {b}")

 
n1 = 2
sla(n1)
print(f'N1 fora vale {n1}')


#PRATICA

def fatorial(num=1):
  f = 1
  for i in range(num,0,-1):
    f *= i
  return f

n = int(input('Digite um número: '))
print(f"O fatorial de {n} é igual a {fatorial(n)}")