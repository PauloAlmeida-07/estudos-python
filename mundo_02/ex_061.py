''' Refaça o EXERCÍCIO 051, lendo o primeiro termo e a razão de uma PA
 mostrando os 10 primeiros termos da progressão usando a estrutura while.'''

n = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razão da PA: '))
t = n
cont = 1

while cont <= 15:
    print('{} -> '.format(t), end='')
    t += razao
    cont += 1
print('FIM')
