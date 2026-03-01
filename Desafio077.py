'''Crie um programa que tenha uma tupla com várias palavras(Não usar acentos).
Depois disso, você deve mostrar, para cada palavra, quais são suas vogais.)'''

palavras = (
    'aprender', 'programar', 'linguagem', 'python',
    'curso', 'gratis', 'estudar', 'praticar',
    'trabalhar', 'programador'
)

for p in palavras:
    print(f'\nNa palavra {p.upper()} temos ', end='')
    for l in p:
        if l.lower() in 'aeiou':
            print(l, end=' ')