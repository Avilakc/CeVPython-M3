''' Faça um programa que tenha uma ista chamada números e duas funções chamadas sorteia() e somaPar().
A primeira função vai sorterar 5 números e vai colocá-los dentro da lista e a segunda função
vai mostrar a soma entre todos os valores pares sorteados pela função anterior. '''

from random import randint

'''from time import sleep

def sorteia(lista):
    print('Os números sorteados foram:',end=' ')
    for cont in range(0,5):
        n = randint(1,10)
        lista.append(n)
        print(f'{n}',end=' ',flush=True)
        sleep(0.3)

def somapar():
    soma=0
    for n in numeros:
        if n  % 2 ==0:
            soma+=n
    print(f'Somando os valores pares de {numeros} temos: {soma}')


numeros = list()
sorteia(numeros)
print()
somapar()'''

numeros = list()

def sorteia():
    for c in range(5):
        numeros.append(randint(0,10))
    print(f'Os números sorteados foram: {numeros}')
    
def somapar():
    soma=0
    for n in numeros:
        if n  % 2 ==0:
            soma+=n
    print(f'Somando os valores pares de {numeros} temos: {soma}')


print('-='*30)
sorteia()
somapar() 