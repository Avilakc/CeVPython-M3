'''Crie um programa que vai ler vários números e colocar-los em uma lista.
Depois disso, crie duas listas extras que vão conter apenas os valores pares e os valores ímpares digitados.
Ao final, mostre o conteúdo das três listas geradas.'''

l= []
lpar= []
limpar = []
while True:
    n = int(input('Digite um número: '))
    l.append(n)

    if n % 2 == 0:
        lpar.append(n)
    else:
        limpar.append(n)
    rsp = str(input('Deseja adicionar mais um número? [S/N]: '))
    if rsp in 'n':
        break
print('='*20)
print(f'Primeira lista: {l}') 
print('='*20)
print(f'Segunda lista: {lpar}')
print('='*20)
print(f'Terceira lista: {limpar}')
print('='*20)

print('Programa encerrado!')