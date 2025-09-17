def fatorial(n, show=False):
  """
  -> Calcula o Fatorial de um número.
  :param n: O número a ser calculado.
  :param show: (opcional) Mostrar ou não a conta.
  :return: O valor do Fatorial de um número n.
  """
  f = 1
  for i in range(n, 0, -1):
    f *= i
    if show:
      if i != 1:
        print(f"{i} x", end=" ")
      if i == 1:
        print(f"{i} =", end=" ")
  return f


print(fatorial(5, True))