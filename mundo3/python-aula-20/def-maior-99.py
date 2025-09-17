from random import randint
from time import sleep
def linha():
  print("===--===" * 8)
def maior(*nums):
  linha()
  print("Analisando valores...", flush=True)
  sleep(2)
  for v in nums:
    print(v, end=" ", flush=True)
    sleep(0.5)
  print(f"Foram informados {len(nums)} valores ao todo.")
  print(f"O maior valor informado foi {max(nums)}.")
  print()

maior(randint(1,20),randint(1,20),randint(1,20),randint(1,20),randint(1,20))
maior(randint(1,20),randint(1,20),randint(1,20),randint(1,20),randint(1,20),randint(1,20),randint(1,20))
maior(randint(1,20),randint(1,20),randint(1,20))