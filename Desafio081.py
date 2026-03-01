'''Crie um programa que vai ler vários números e colocar em uma lista.
Depois disso, mostre:
A) Quantos números foram digitados. 
B) A lista de valores ordenada de forma decrescente. 
C) Se o valor 5 foi digitado e está ou não na lista.'''
c = 0
lista = []
while True:
    n = int(input('Digite um numero: '))
    c+=1
    lista.append(n)
    rsp = str(input('Deseja adicionar mais números? [S/N]: ')).lower()
    if rsp == 'n':
        break
print(f'{c} números foram digitados!')
print(f'Lista ordenanda em ordem decrescente: {sorted(lista, reverse=True)}')
if 5 in lista:
    print('O valor 5 está na lista!')
else:
    print('O valor 5 não está na lista!')