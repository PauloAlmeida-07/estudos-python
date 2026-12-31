'''Faça um programa que leia um número qualquer e mostre o seu fatorial.'''


# Importando a biblioteca math e usando o método factorial:
'''from math import factorial
n = int(input('Digite um número e descubra teu fatorial: '))
f = factorial(n)
print('O fatorial de {} é {}.'.format(n, f))'''


# Usando o laço while:
'''n = int(input('Digite um número e descubra seu fatorial: '))
c = n
f = 1
print('{}! =  '.format(n), end='')
while c != 0:
    print('{}'.format(c),  end='')
    if c > 1:
        print(' X ', end='')
    else:
        print(' = ', end='')
    f *= c
    c -= 1
print('{}'.format(f))'''


# Usando o laço for:
n = int(input('Digite um número e descubra seu fatorial: '))
c = n
f = 1
print('{}! =  '.format(n), end='')
for c in range(c, 0, -1):
    print('{}'.format(c),  end='')
    if c > 1:
        print(' X ', end='')
    else:
        print(' = ', end='')
    f *= c
    c -= 1
print('{}'.format(f))