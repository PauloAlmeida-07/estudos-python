'''Escreva um programa que faça o computador "pensar" em um número inteiro entre 0 e 5 e peça ao usuário
tentar descobrir qual foi o número escolhido pelo computador. O programa deverá escrever na tela se o 
usuário venceu ou perdeu.'''

from random import randint
from time import sleep
maquina = randint(0, 5) # faz a maquina "pensar" em um número.
print('Vou pensar em um número entre 0 e 5, tente advinhar...')
print('*' * 40)
player = int(input('Em que número eu pensei? '))
print('THAN THAAN THAN THAAAAAAAAAN....')
sleep(3)
if player == maquina:
    print('EITA PORRA!!! Você advinhou!! me venceu!!')
else:
    print('GANHEI!! Eu pensei no número {} e não no {}!'.format(maquina, player))

