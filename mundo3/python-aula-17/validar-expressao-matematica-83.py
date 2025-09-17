# correta
expressao = str(input("Digite uma expressão matemática: "))
lista_parenteses = []
for simb in expressao:
  if simb == '(':
    lista_parenteses.append('(')
  elif simb == ')':
    if len(lista_parenteses) > 0:
      lista_parenteses.pop()
    else:
      lista_parenteses.append(')')
      break
if len(lista_parenteses) == 0:
  print('Sua expressão está válida!')
else:
  print('Sua expressão está errada')

# tentativa 
j = 0

for carac in expressao:
  if carac == "(":
    lista_parenteses.append(carac)
  if carac == ")":
    lista_parenteses.append(carac)

if len(lista_parenteses) % 2 != 0 or lista_parenteses[0] == ")" or lista_parenteses[len(lista_parenteses)-1] == "(":
  print("Expressão inválida")
else:
  print(lista_parenteses)
  # for i in range(1, len(lista_parenteses)):
  #   if lista_parenteses[j] == "(" and lista_parenteses[i] == "(" or lista_parenteses[j] == "(" and lista_parenteses[i] == ")":

     
  
