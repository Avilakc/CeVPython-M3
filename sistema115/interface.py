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


def linha(tam=35):
    return '-'*tam


def cabeçalho(txt):
    print(linha())
    print(txt.center(35))
    print(linha())


def menu(lista):
    cabeçalho('MENU PRINCIPAL')
    c = 1
    for item in lista:
        print(f'\033[33m{c}\033[m - \033[34m{item}\033[m')
        c+=1
    print(linha())
    opc = leiaint('\033[32mSua Opção: \033[m')
    return opc