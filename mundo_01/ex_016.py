#crie um programa que leia um número Real pelo teclado e mostre sua porção inteira.
# ex: Digite um número: 6.127 ----> Aparte inteira é 6.

import math
n = float(input('Digite um número Real: '))
print('O número digitado foi {} e sua porção inteira é {}'.format(n, math.trunc(n)))

# OU

'''n = float(input('Digite um número Real: '))
print('O número digitado foi {} e sua porção inteira é {}'.format(n, int(n)))'''


