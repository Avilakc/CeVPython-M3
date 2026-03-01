'''
Faça um programa que tenha uma função chamada contador(), que receba três parâmetros: inicio,fim e passo
e realize a contagem.

Seu programa tem que realizar três contagens através da função criada:

A) De 1 até 10 de 1 em 1 
B) de 10 até 0 de 2 em 2
C) Uma contagem personalizada.
'''
from time import sleep

def msg():
    print('-='*20)

def contador(i,f,p):
    if p < 0:
        p*= -1
    if p == 0:
        p=1
    print()
    msg()
    print(f' Contagem de {i} até {f} de {p} em {p}')
    sleep(2)
    if i < f:
        while i <= f:
            print(f'{i}',end=' ',flush=True)
            sleep(0.5)
            i+=p
    else: 
        while i >=f:
            print(f'{i}',end=' ',flush=True)
            sleep(0.5)
            i -= p

contador(1,10,1)
contador(10,0,2)
msg()
print('Contagem Pesonalizada: ')

inicio = int(input('Ínicio: '))
fim = int(input('Fim: '))
passo = int(input('Passo: '))
contador(inicio,fim,passo)