'''Crie um programa que leia vários números inteiros pelo teclado até que o usuário digite o valor 999 (condição de parada) e, ao final,
mostre quantos números foram digitados e qual foi a soma entre eles, desconsiderando o 999.'''

'''n = 0
cont = 0
soma = 0
while n < 999:
    n = int(input('Digite um número: (999 para parar) '))
    cont += 1
    soma += n
print('Foram {} número digitados e a soma entre eles é {}.'.format(cont - 1, soma - 999))'''

# Solução do professor.

n = cont = soma = 0
n = int(input('Digite um número: (999 para parar) '))
while n != 999:
    soma += n
    cont += 1
    n = int(input('Digite um número: (999 para parar) '))
print('Foram {} número digitados e a soma entre eles é {}.'.format(cont, soma ))

