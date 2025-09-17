filmes = {
  "titulo": 'Star Wars',
  "ano": 1977,
  "diretor": 'George Lucas'
}

print(filmes.values()) # dict_values(['Star Wars', 1977, 'George Lucas'])
print(filmes.keys()) # dict_keys(['titulo', 'ano', 'diretor'])
print(filmes.items()) # dict_items([('titulo', 'Star Wars'), ('ano', 1977), ('diretor', 'George Lucas')])

# del filmes['ano']

# filmes['titulo'] = 'Avengers'

filmes['elenco'] = 'Peter'
 
for k, v in filmes.items(): 
  print(f"O {k} é {v}")
  # O titulo é Pedro
  # O ano é 1977
  # O diretor é George Lucas
  # O elenco é Peter

  # estado = {}
  # brasil = []

  # for i in range(0,3):
  #   estado['uf'] = str(input('Unidade Federativa: '))
  #   estado['sigla'] = str(input("Sigla do Estado: "))
  #   brasil.append(estado.copy())

  # for estado in brasil:
  #   print(estado) 
dados_jogador = {
  'gols': [2,1,0,0,3]
}
print(dados_jogador['gols'][0])