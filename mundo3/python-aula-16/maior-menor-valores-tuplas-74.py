from random import randint

num_aleatorios = (randint(1,10), randint(1,10), randint(1,10), randint(1,10), randint(1,10))

for numero in num_aleatorios:
  print(f"{numero} ->", end = " ")
print("FIM")
# print(num_aleatorios)
print("=--=" * 10)
print(f"O menor número foi o {sorted(num_aleatorios)[0]} e o maior foi o {sorted(num_aleatorios)[len(num_aleatorios)-1]}")