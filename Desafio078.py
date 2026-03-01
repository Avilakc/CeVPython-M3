'''Faça um programa que leia 5 valores númericos e guarde-os em uma lista
No final, mostre qual foi o maior e o menor valor digitado e as suas respectivas posições na lista'''

n = [int(input('Digite o primeiro valor: ')),
int(input('Digite o segundo valor: ')),
int(input('Digite o terceiro valor: ')),
int(input('Digite o quarto valor: ')),
int(input('Digite o quinto valor: '))]


print(f'Os valores digitados foram {n}')
print(f'O maior valor digitado foi {max(n)} e está na posição {n.index(max(n))+1}')
print(f'O menor valor digitado foi {min(n)} e está na posição {n.index(min(n))+1}')