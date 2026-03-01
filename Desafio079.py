'''Crie um programa onde o usuário possa digitar vários valores númericos e cadastre-os em uma lista.
Caso o número já exista lá dentro, ele não será adicionado.
No final, serão exibidos todos os valores únicos digitados em ordem crescente.'''


num = list()
while True:
    n = int(input('Digite um número: '))
    if n not in num:
        num.append(n)
        print('Valor adicionado com sucesso!')
    elif n in num:
        print('Este valor já foi adicionado anteriormente!')
    r = str(input('Deseja continuar? [S/N]')).lower()
    if r in 'n':
        break
print(f'Os valores digitados foram {sorted(num)}')