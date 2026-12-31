'''criar um programa que leia o ano de nascimento de sete pessoas e, no final,
mostre quantas pessoas ainda não atingiram a maioridade e quantas já são maiores.'''

from datetime import date

hoje = date.today().year
maior = 0
menor = 0

for i in range(0, 7):
    nasc = int(input('E que ano a pessoa {} nasceu? '.format(i + 1)))
    idade = hoje - nasc
    if idade < 21:
        menor += 1
    else:
        maior += 1
print('Tivemos um total de:\n{} pessoas menores de idade\nE um total de {} maiores de idade'.format(menor, maior))
