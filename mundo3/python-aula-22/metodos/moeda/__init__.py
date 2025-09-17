def aumentar(q, aumento, formatar=False):
  p = q + (q * aumento / 100)
  if formatar:
    return moeda(p)
  else:
    return p

def diminuir(q, reducao, formatar=False):
  p = q - (q * reducao / 100)
  if formatar:
    return moeda(p)
  else:
    return p

def dobro(q, formatar=False):
  p = q   * 2
  if formatar:
    return moeda(p)
  else:
    return p


def escreva(txt):
  tmn = len(txt) + 12
  print("~"* tmn)
  print(f"{txt:^{tmn}}")
  print("~"* tmn)


def metade(q, formatar=False):
    
  p = q / 2
  if formatar:
    return moeda(p)
  else:
    return p

def moeda(m):
  return f"R${m:.2f}".replace('.', ',')


def resumo(v, aumento, redução):
  tmn = len(str(v)) + 3
  escreva('Resumo do Valor')
  print(f"{'Preço analisado:':<20} {moeda(v):>{tmn}}")
  print(f"{'Dobro do preço:':<20} {dobro(v, True):>{tmn}}")
  print(f"{'Metade do preço:':<20} {metade(v, True):>{tmn}}")
  print(f"{f'{aumento}% de aumento:':<20} {aumentar(v,aumento, True):>{tmn}}")
  print(f"{f'{redução}% de redução:':<20} {diminuir(v,redução, True):>{tmn}}")
  
  