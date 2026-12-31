'''Faça um programa que leia a largura e altura de uma parede em metros, calcule a sua área e a quantidade de tinta 
necessária para pinta-la, sabendo que cada litro de tinta pinta uma área de 2 metros quadrados.'''
altura = float(input('Digite a altura da parede: '))
largura = float(input('Digite a largura da parede: '))
area = altura * largura
quantidade = area / 2
print('Sua parede tem a dimensão de {}X{} e sua área é de {}m² .'.format(altura, largura, area))
print('Para pintar essa parede serão necessários {}l de tinta.'.format(quantidade))
