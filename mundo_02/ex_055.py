'''Faça um programa que leia o peso de cinco pessoas. No final, mostre qual foi o maior e o menor peso lidos.'''

menor = 0
maior = 0
for i in range(1, 6):
    peso = float(input('Digite o peso da pessoa {} : '.format(i)))
    if i == 1:
        menor = peso
        maior = peso
    else:
        if peso < menor:
            menor = peso
        if peso > maior:
            maior = peso
print('O menor peso digitado foi {}\nE o maior peso foi {}.'.format(menor, maior))
