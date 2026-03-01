'''Aprimore o desafio anterior, mostrando no final:
A) A soma de todos os valores pares digitados
B) A soma dos valores da terceira coluna.
C) O maior valor da segunda linha.'''
''' [0.0][0.1][0.2]
    [1.0][1.1][1.2]
    [2.0][2.1][2.2]  '''

spar = m = sc = 0
matriz = [[0,0,0],[0,0,0],[0,0,0]]
for l in range(0,3):
    for c in range(0,3):
        matriz[l][c] = int(input(f'Digite um valor para [{l},{c}]: '))
print('='*30)
for l in range(0,3):
    for c in range(0,3):
        print(f'{matriz[l][c]:^5}',end='')
        # A) A soma de todos os valores pares digitados.
        if matriz[l][c] % 2 ==0:
            spar +=matriz[l][c]
    print()
print('='*30)
print(f'A soma dos valores Pares é: {spar}')
# B) A soma dos valores da terceira coluna.
for l in range(0,3):
    sc +=matriz[l][2]
print(f'A soma dos valores da terceira coluna é: {sc}')
# C) O maior valor da segunda linha.
for c in range(0,3):
    if c == 0:
        m = matriz[1][c]
    elif matriz[1][c] > m:
        m=matriz[1][c]
print(f'O maior valor da segunda linha é: {m}')