'''Faça um programa que jogue par ou impar com o computador. O programa só será interrompido 
quando o jogador perder, mostrando o total de vitórias consecutivas que ele conquistou no final do jogo.'''

from random import randint
v = 0
while True:
    player = int(input('Digite um valor: '))
    maquina = randint(0, 10)
    total = player + maquina
    tipo = ' '
    while tipo not in 'PI':
        tipo = str(input('Par ou Impar? ')).strip().upper()[0]
    print(f'Você jogou {player} e eu {maquina}, total de {total} ', end='')
    print('DEU PAR' if total % 2 == 0 else 'DEU ÍMPAR')
    if tipo == 'P':
        if total % 2 == 0:
            print('Tu GANHOU!!! HAHAHA')
            v += 1
        else:
            print('PERDEEEEEU!!')
            break
    elif tipo == 'I':
        if total % 2 == 1:
            print('VENCEU!!! tu é bom mesmo!!')
        else:
            print('PERDEU!!')
            break
    print('Mais uma rodada?')
print(f'FINISH! você venceu {v} vezes.')
