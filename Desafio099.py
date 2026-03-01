'''
Faça um programa que tenha uma função chamada maior(), que receba vários parâmetros com valores inteiros.
Seu programa tem que analisar todos os valores e dizer qual deles é o maior.
'''
def msg():
    print('-='*20)
    print('Analisando os valores...') 
    
def maior(*num):
    if len(num) == 0:
        print('Foram informados 0 valores ao todo.') 
        print('O maior valor informado foi 0.')
    else:
        m = max(num)
        print(f'Foram informados os valores {num} e ao todo são {len(num)} valores.')
        print(f'O maior valor informado foi {m}.')

msg()
maior(8,5,3)
msg()
maior(63,7,111,102,75)
msg()
maior(-1,0,-2,-5)
