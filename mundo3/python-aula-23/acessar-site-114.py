import urllib
import urllib.request

url = 'http://pudim.com.br'
try:
  site = urllib.request.urlopen(url)
except urllib.error.URLError:
  print('O site não está acessível no momento.')
else:
  print('Consegui acessar o site com sucesso!')
  print(site.read())