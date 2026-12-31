'''Escreva um programa que leia um número inteiro qualquer e peça para o usuário
escolher qual será a BASE DE CONVERSÃO:
- 1 para binário
- 2 para octal
- 3 para hexadecimal'''

print('\033[0;33;47mBASE DE CONVERSÃO\033[m')
print('=' * 30)

n = int(input('Digite um número para conversão: '))
print('Escolha uma das bases para conversão:\n[ 1 ] para Binário\n[ 2 ] para Octal\n[ 3 ] para Hexadecimal')
escolheu = int(input('Sua escolha de conversão: '))

if escolheu == 1:
    print('a conversão de {} para Binário é igual a {}'.format(n, bin(n)[2:]))
elif escolheu == 2:
    print('A conversão de {} para Octal é igual a {}'.format(n, oct(n)[2:]))
elif escolheu == 3:
    print('A conversão de {} para Hexadecimal é igual a {}'.format(n, hex(n)[2:]))
else:
    print('Opção inválida.')
    
