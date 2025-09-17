def soma(a,b):
  print(f'A = {a} e B = {b}')
  s = a + b
  print(f'A soma de A + B é igual a = {s}')

n1 = int(input("Digite um número inteiro: "))
n2 = int(input("Digite outro número inteiro: "))

soma(n1,n2)


def contador(*num):
  s = 0
  for i in num:
    s = s + i
  print(s)

contador(2,1,7)
contador(9,5,6,2,4,8,3)

def dobra(lst):
  pos = 0
  while pos < len(lst):
    lst[pos] *= 2
    pos += 1
valores = [6,5,4,2,3,8,2,0]
dobra(valores)
print(valores)