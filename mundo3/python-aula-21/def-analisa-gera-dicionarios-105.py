infos = {}
def notas(*notas, situacao=False):
  c = 1
  maior = 0
  menor = 0
  soma = 0
  infos['total'] = len(notas)
  for n in notas:
    if c == 1:
      maior = n
      menor = n
    if n > maior:
      maior = n
    if n < menor:
      menor = n
    soma += n
    c += 1
  infos['maior'] = maior
  infos['menor'] = menor
  infos['média'] = soma / len(notas)
  if situacao:
    if infos['média'] >= 7:
      infos['situação'] = "Boa"
    elif infos['média'] <= 5:
      infos['situação'] = "Ruim" 
    else:
      infos['situação'] = "Razoável"
  
  return infos
print(notas(5.5, 9.5, 10, 6.5, situacao=True))
