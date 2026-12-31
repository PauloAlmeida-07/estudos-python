'''Faça um programa que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo.'''

import math
angulo = float(input('Digite o ângulo: '))
seno = math.sin(math.radians(angulo)) # tive que converter para radiano
cosseno = math.cos(math.radians(angulo)) # idem
tangente = math.tan(math.radians(angulo)) # idem
print('O ângulo de {:.2f} tem\n Seno de {:.2f}\n Cosseno de {:.2f}\n Tangente de {:.2f}'.format(angulo, seno, cosseno, tangente))

