'''
Faça um programa que tenha uma funçao chamada escreva(), que receba um texto qualquer como parâmetro e mostre
uma mensagem com tamanho adaptável.
Ex: escreva(Olá,Mundo!)
Saída:
~~~~~~~~~~~~
 Ola,Mundo!
~~~~~~~~~~~~
'''

def escreva(msg):
    print('~' * (len(msg) + 4))
    print(f'  {msg}')
    print('~' * (len(msg) + 4))

escreva('CeV')

'''def escreva(msg):
    tam = len(msg) + 4
    print('~'* tam)
    print(f'  {msg}')
    print('~'*tam)

escreva('Carro')'''