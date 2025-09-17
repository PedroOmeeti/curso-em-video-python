vinte_primeiros_colocados = (
    "Flamengo",
    "Cruzeiro",
    "Bragantino",
    "Bahia",
    "Palmeiras",
    "Botafogo",
    "Fluminense",
    "Atlético-MG",
    "Corinthians",
    "Ceará",
    "Mirassol",
    "Grêmio",
    "Santos",
    "Internacional",
    "Vasco",
    "São Paulo",
    "Vitória",
    "Juventude",
    "Fortaleza",
    "Sport"
)
print("=--=" * 15)
print("Os 5 primeiros colocados são: ")
for pos, time in enumerate(vinte_primeiros_colocados[0:5]):
  print(f"{pos+1}. {time}")

print("=--=" * 15)

print("Os últimos 4 colocados da tabela são: ")
pos = vinte_primeiros_colocados.index(vinte_primeiros_colocados[-4])
for time in vinte_primeiros_colocados[-4:]:
  print(f"{pos+1}. {time}")
  pos += 1

print("=--=" * 15)

print("Lista dos times em ordem alfabetica: ")
print(sorted(vinte_primeiros_colocados))

print("=--=" * 15)

print("Posição do time do Palmeiras: ")
pos = vinte_primeiros_colocados.index("Palmeiras")
print(f"O Palmeiras está na posição {pos+1} do Brasileirão")