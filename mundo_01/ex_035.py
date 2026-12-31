'''Desenvolva um programa que leia o comprimento de três retas e diga ao usuário 
se elas podem ou não formar um triângulo.'''

r1 = int(input('Primeiro seguemento: '))
r2 = int(input('Segundo seguemento: '))
r3 = int(input('Terceiro seguemento: '))

if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print('Esses seguementos FORMAM um triângulo!!')
else:
    print('Esses seguementos NÃO formam um triângulo!!!')
