''' Crie um programa que tenha a função leiaint() que vai funcionar de forma semelhante à função input() do python.
Só que fazendo a validação para aceitar apenas 1 valor númerico.

Ex: n = leiaint('Digite um número')
'''

def leiaint(msg):
    while True:
        v = input(msg)
        if v.isnumeric():
            return int(v)
        else:
            print('\033[0;31mERRO! Dígite um valor númerico inteiro.\033[m')


# Programa principal
n = leiaint('Dígite um número: ')
print(f'Você digitou o número: {n}')