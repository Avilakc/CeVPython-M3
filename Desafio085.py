'''Crie um programa onde o usuário possa digitar sete valores números e cadastre-os em uma única lista
que mantenha separados os valores pares e ímpares.No final, mostre os valores pares e ínpares em ordem crescente (de forma separada).
'''
lista = [[], []]
n = 0
for c in range(1,8):
    n = int(input(f'Digite o {c} valor: '))
    if n % 2 == 0:
        lista[0].append(n)
    else:
        lista[1].append(n)
print(f'Os valores Pares digitados foram: {lista[0]}')
print('='*20)
print(f'Os valores Ímpares digitados foram: {lista[1]}')