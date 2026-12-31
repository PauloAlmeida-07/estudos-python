'''Faça um programa que leia o nome completo de uma pessoa, mostrando em seguida o primeiro e o ultimo nome separadamente.'''

nome = str(input('Digite seu nome completo: '))
n = nome.title().split()
print('Seu primeiro nome é {}\nE seu último nome é {}.'.format(n[0], n[len(n) - 1]))

