def escreva(txt):
  tmn = len(txt) + 4
  print("~"* tmn)
  print(f"{txt:^{tmn}}")
  print("~"* tmn)

escreva('Olá, Mundo!')
escreva('CeV')
escreva('Curso de Python no Youtube')