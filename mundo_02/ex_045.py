'''Crie um programa que faça o computador jogar Jokenpô com você.'''

from random import randint
from time import sleep

itens = ('pedra', 'papel', 'tesoura')
maquina = randint(0,2)

#print('A máquina escolheu {}'.format(itens[maquina]))
print('''Qual sua escolha??
[ 0 ] PEDRA
[ 1 ] PAPEL
[ 2 ] TESOURA''')
jogador = int(input('iaê, qual a tua jogada?? '))
print('JOOO...')
sleep(1)
print('KEN...')
sleep(1)
print('POOOÔ!!!')
print('*' * 35)
print('Eu joguei {}'.format(itens[maquina]))
print('Você jogou {}'.format(itens[jogador]))
print('*' * 35)
if maquina == 0:
    if jogador == 0:
        print('EMPATOU!')
    elif jogador == 1:
        print('JOGADOR VENCEU!! parabêns você me venceu!! na próxima voc não me escapa HAHAHA')
    elif jogador == 2:
        print('HAHAHA EU TE VENCI OTÁRIO!!! MORDE AS COSTAS TROUXA KKKKKK')
    else:
        print('JOGADA INVALIDA, presta atenção vacilão!')
elif maquina ==1:
    if jogador == 0:
        print('HAHAHA EU TE VENCI OTÁRIO!!! MORDE AS COSTAS TROUXA KKKKKK')
    elif jogador == 1:
        print('EMPATOU!')
    elif jogador == 2:
        print('JOGADOR VENCEU!! parabêns você me venceu!! na próxima voc não me escapa HAHAHA')
    else:
        print('JOGADA INVALIDA, presta atenção vacilão!')
elif maquina == 2:
    if jogador == 0:
        print('JOGADOR VENCEU!! parabêns você me venceu!! na próxima voc não me escapa HAHAHA')
    elif jogador == 1:
        print('AHAHA EU TE VENCI OTÁRIO!!! MORDE AS COSTAS TROUXA KKKKKk')
    elif jogador == 2:
        print('EMPATOU!')
    else:
        print('JOGADA INVALIDA, presta atenção vacilão!')

