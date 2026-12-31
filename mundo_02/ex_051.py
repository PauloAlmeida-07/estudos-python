'''Desenvolva um programa que leia o primeiro termo e a razão de uma PA (Progressão Aritmética).
No final, mostre os 10 primeiros termos dessa progressão.'''

termo_1 = int(input('Primeiro termo: '))
razao = int(input('Razão: '))
termo_10 = termo_1 + (10 - 1) * razao

for i in range(termo_1, termo_10 + razao, razao):
    print('{}'.format(i), end=', ')
print('Fim.')
