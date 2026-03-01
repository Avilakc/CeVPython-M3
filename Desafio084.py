''' faça um programa que leia o nome e peso de várias pessoas, guardando tudo em uma lista.
No final, mostre:
A) Quantas pessoas foram cadastradas. 
B) Uma listagem com as pessoas mais pesadas.
C) Uma listagem com as pessoas mais leves.'''

temp = []
lista = []
ma = mn = 0
while True:
    temp.append(str(input('Nome: ')))
    temp.append(int(input('Peso: ')))
    if len(lista) == 0:
        ma = mn = temp[1]
    else:
        if temp[1] > ma:
            ma = temp[1]
        if temp[1] < mn:
            mn = temp[1]
    lista.append(temp[:])
    temp.clear()
    rsp = str(input('Deseja adicionar mais pessoas? [S/N]: ')).strip().lower()[0]
    if rsp in 'n':
        break
print('='*30)
print(f'Você cadastrou {len(lista)} Pessoas.')
print('='*30)
print(f'O maior Peso foi de {ma} KG. Peso de: ',end=' ')
for p in lista:
    if p[1] == ma:
        print(f'{p[0]}',end=' ')
print()
print(f'O menor Peso foi de {mn} KG. Peso de: ',end=' ')
for p in lista:
    if p[1] == mn:
        print(f'{p[0]}',end=' ')
print()