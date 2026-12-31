'''Crie um programa que simule o funcionamento de um caixa eletrônico. No início,
pergunte ao usuário qual será o valor a ser sacado (número inteiro) e o programa vai informar
 quantas cédulas de cada valor serão entregues.
 Obs: Considera que o caixa tem possui cédulas de R$ 50, 20, 10, 1.'''

print('\033[4;32;43CAIXA ELETRÔNICO\033[m')

valor = int(input('Digite o valor que deseja sacar: R$'))
total = valor
notas = 50
total_notas = 0
while True:
    if total >= notas:
        total -= notas
        total_notas += 1
    else:
        if total_notas > 0:
            print(f'Total de {total_notas} cédulas de R${notas}')
        if notas == 50:
            notas = 20
        elif notas == 20:
            notas = 10
        elif notas == 10:
            notas == 1
        total_notas = 0
        if total == 0:
            break
print('#' * 37)
print('O BANCO ALMEIDA agradece a preferência. ')

