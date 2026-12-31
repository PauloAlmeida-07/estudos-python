'''Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triängulo retängulo,
calcule e mostre o comprimento da hipotenusa.'''

import math
cateto_o = float(input('digite o comprimento do cateto oposto: '))
cateto_a = float(input('Digite o comprimento do cateto adjacente: '))
hipotenusa = math.hypot(cateto_o, cateto_a)
print('Neste caso o comprimento da hipotesa é de {:.2f}'.format(hipotenusa))

# OU

'''cateto_o = float(input('digite o comprimento do cateto oposto: '))
cateto_a = float(input('Digite o comprimento do cateto adjacente: '))
hipotenusa = (cateto_o ** 2 + cateto_a ** 2) ** (1/2)
print('Neste caso o comprimento da hipotesa é de {:.2f}'.format(hipotenusa))'''