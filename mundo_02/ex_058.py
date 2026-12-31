'''Melhore o jogo do EXERCICÍO 028 onde o computador vai "pensar" em um número entre 0 e 10.
Só que agora o jogador vai tentar adivinhar até acertar, mostrando no final quantos palpites foram necessários para vencer'''

from random import randint
from time import sleep

maquina = randint(0, 5) # faz a maquina "pensar" em um número.

print('Vou pensar em um número entre 0 e 5, tente advinhar...')
print('*' * 40)

advinhou = False
palpites = 0
while not advinhou:
    player = int(input('Em que número eu pensei? '))
    palpites += 1
    print('THAN THAAN THAN THAAAAAAAAAN....')
    sleep(3)
    if player == maquina:
        advinhou = True
    else:
        if player < maquina:
           print('Um pouquinho mais hehe, tenta denovo...')
        elif player > maquina:
            print('Pouco menos... vai denovo...')
print('EITA PORRA!!! Você advinhou!! me venceu com {} palpites!!'.format(palpites))
