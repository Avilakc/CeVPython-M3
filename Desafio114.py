'''Crie um código em python que identifique se um site esá diponível pelo computador utilizado'''

from urllib import request 

try:
    site = request.urlopen('https://www.youtube.com/')
except:
    print('\033[31mNão foi possível acessar o Youtube.\033[m')
else:
    print('\033[32mFoi possível acessar o Youtube!\033[m')