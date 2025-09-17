def voto(ano_nasc=2000):
  from datetime import datetime

  idade = datetime.now().year - ano_nasc
  if idade < 16:
    return f"Com {idade} anos: VOTO NEGADO"
  elif idade >= 16 and idade < 18 or idade > 65:
    return f"Com {idade} anos: VOTO OPCIONAL"
  else:
    return f"Com {idade} anos: VOTO OBRIGATÓRIO"

r = int(input("Em que ano você nasceu? "))
print(voto(r))