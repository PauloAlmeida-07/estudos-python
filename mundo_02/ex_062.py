'''Melhore o Exercício 061, perguntando ao usuário se ele quer mostrar mais alguns termos.
O programa encerra quando ele disser que quer mostar 0 termos.'''

n = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razão da PA: '))
t = n
cont = 1
tot = 0
mais = 10

while mais != 0:
    tot += mais
    while cont <= tot:
        print('{} -> '.format(t), end='')
        t += razao
        cont += 1
    print('PAUSA')
    mais = int(input('Quantos termos você quer mostrar a mais? '))
print('Foram mostrados um total de {} termos.'.format(tot))
ww

