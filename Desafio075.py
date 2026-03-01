'''Desenvolva um programa que leia quatro valores pelo teclado e guarde-os em uma tupla. 
No final. Mostre: 
A) Quantas vezes apareceu o valor 9 
B) Em que posição foi digitado o primeiro valor 3. 
C) Quais foram os números pares.'''


n = (int(input('Digite o primeiro número: ')),
    int(input('Digite o segundo número: ')),
    int(input('Digite o terceiro número: ')),
    int(input('Digite o quarto número: ')))

print(f'O valor 9 apareceu {n.count(9)} vezes.')
if 3 in n:
    print(f'O valor 3 apareceu na posição: {n.index(3)+1}')
else:
    print('O valor 3 não foi digitado!')
print('Os valores pares digitados foram' , end=' ')
for c in n:
    if c % 2 ==0:
        print(c, end=' ')