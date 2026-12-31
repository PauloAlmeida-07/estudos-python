'''Crie um programa que leia o nome de uma cidade e diga se ela começa ou não com o nome Santo.'''

cidade = str(input('Digite o nome da cidade em que você nasceu: ')).strip().title()
c = cidade.split()
#print('Santo' in c[0])

print(cidade[:5] == 'Santo') # as duas opções que fiz da na mesma, tem a mesma falha, o nome da cidade de santos tbem da como verdadeiro.
