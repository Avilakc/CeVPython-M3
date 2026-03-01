'''
Faça um mini-sistema que utilize o Interactive Help do Python.
O usuário vai digitar o comando e o manual vai aparecer.
Quando o usuário digitar a palavra 'FIM', o programa será encerrado.
'''

c = ('\033[m',              # 0 - sem cor
     '\033[0;30;41m',       # 1 - vermelho
     '\033[0;30;42m',       # 2 - verde
     )
def ajuda(com):
    help(com)

def titulo(msg,cor=0):
    tam = len(msg) + 4
    print(c[cor],end='')
    print('~'*tam)
    print(f'  {msg}')
    print('~'*tam)
    print(c[0],end='')

#Programa Principal
comando = ''
while True:
    titulo('SITEMA DE AJUDA PyHELP',2)
    comando=str(input('Função ou Biblioteca > '))
    if comando.upper() == 'FIM':
        break
    else:
        ajuda(comando)
titulo('ATÉ LOGO',1)