'''
Rescreva a função leiaint() do exercicio 104, incluindo agora a possibilidade de digitação de tipo inválido.
Aproveite e crie também uma função leia float() com a mesma funcionalidade.
'''

def leiaint(msg):
    while True:
        try:
            num= int(input(msg)) 
        except (ValueError,TypeError):
            print('\033[0;31mERRO: Por Favor, digite um número inteiro válido.\033[m')
            continue
        except(KeyboardInterrupt):
            print('\033[0;31mEntrada de dados interrompida pelo usuário.\033[m')
            return 0
        else:
            return num

def leiafloat(msg=0):
    while True:
        try:
            lf = float(input(msg)).replace(',','.')
        except(ValueError,TypeError):
            print('\033[0;31mERRO: Por favor, digite um número Real válido.\033[m')
            continue
        except(KeyboardInterrupt):
            print('\033[0;31mEntrada de dados interrompida pelo usuário.\033[m')
            return 0
        else:
            return lf
        
n1 = leiaint('Digite um número inteiro: ')
n2 = leiafloat('Digite um número real: ')
print(f'O valor inteiro digitado foi {n1} e o valor real digitado foi {n2}')



'''def leiafloat(msg=0):
    while True:
        try:
            lf = input(f'\033[37m{msg}').strip().replace(',','.')
            if lf.isalpha() or lf == '':
                print(f'\033[0;31mERRO: Por favor, digite um número Real válido.\033[m')
            else:
                return float(lf)
        except KeyboardInterrupt:
            print('Usuário preferiu não digitar esse número.')'''