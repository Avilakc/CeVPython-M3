def leiadinheiro(msg):
    while True:
        ld = input(f'\033[37m{msg}').strip().replace(',','.')
        if ld.isalpha() or ld == '':
            print(f'\033[0;31mERRO! \'{ld}\' é um Preço Invalido!')
        else:
            return float(ld)



''' while True:
        ld = input(f'\033[37m{msg}')
        if ld.isnumeric():
            return float(ld)
        else:
            print(f'\033[0;31mERRO! \'{ld}\' é um Preço Invalido!')'''