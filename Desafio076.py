'''Crie um programa que tenha uma tupla única com nomes de produtos e seus preços, na sequência.
No Final, mostre uma listagem de preços, organizando os dados em forma tabular.'''

lista = ('Lápis', 2.00, 
'Borracha', 2.25, 
'Caderno', 15.99,
'Estojo', 19.99, 
'Garrafa', 22.75, 
'Lancheira', 49.99)

print('=' * 30)
print(f'{'LISTAGEM DE PREÇOS':^30}')
print('=' * 30)
for pos in range(0, len(lista)):
    if pos % 2 == 0:
        print(f'{lista[pos]:.<20}', end='')
    else:
        print(f'R${lista[pos]:>8.2f}')
print('='*30)