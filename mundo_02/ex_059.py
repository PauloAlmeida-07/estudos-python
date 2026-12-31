'''Crie um programa que leia dois valores e mostre um menu na tela:
• [ 1 ] somar
• [ 2 ] multiplicar
• [ 3 ] maior
• [ 4 ] novos números
• [ 5 ] sair do programa
Seu programa deverá realizar a operação solicitada em cada caso.'''

from time import sleep
n1 = int(input('Digite o primeiro valor: '))
n2 = int(input('Digite o segundo valor: '))
menu = 0

while menu != 5:
    print('[ 1 ] para somar\n[ 2 ] para multiplicar\n[ 3 ] para maior\n[ 4 ] para novos números\n[ 5 ] para sair do programa')
    menu = int(input('Digite a sua opção: '))
    if menu == 1:
        soma = n1 + n2
        print('A soma de {} com {} é {}'.format(n1, n2, soma))
    elif menu == 2:
        multiplica = n1 * n2
        print('A multiplicação de {} com {} é {}'.format(n1, n2, multiplica))
    elif menu == 3:
        if n1 > n2:
            maior = n1
            print('O maior é {}'.format(maior))
        else:
            maior = n2
            print('o maior é {}'.format(maior))
    elif menu == 4:
        print('Digite os novos valores:')
        n1 = int(input('Digite o primeiro valor: '))
        n2 = int(input('Digite o segundo valor: '))
    elif menu == 5:
        print('Encerrando programa...')
    else:
        print('Opção inválida, digite novamente.')
    print('*' * 39)
    sleep(2)
print('PROGRAMA ENCERRRADO.')
