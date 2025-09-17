palavras = ("Batata", "Manga", "Elefante", "Otorrinolaringologista", "Desafio", "Aço", "Tamandua Bandeira", "Exercicio", "Python", "Selenium", "Katarina")
vogais = "aeiou"
for palavra in palavras:
  print(f"\nA palavra {palavra.upper()} tem", end=" ")
  contador = 0
  while contador < len(palavra):
    if palavra[contador].lower() in vogais:
      print(f"{palavra[contador].lower()}", end=" ")
    contador += 1