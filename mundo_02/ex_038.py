'''Escreva um programa que leia dois números inteiros e compare-os.
mostranda na tela uma mensagem:
- o primeiro valor é maior
- o segundo valor é maior
- não existe valor maior ou menor, os dois são iguais.'''

print('\033[4;31;47mMAIOR,  MENOR OU IGUAL\033[m')

n1 = int(input('Primeiro número: '))
n2 = int(input('Segundo número: '))

if n1 > n2:
    print('O \033[0;31mPRIMEIRO\033[m número é o maior.')
elif n2 > n1:
    print('O \033[0;31mSEGUNDO\033[m número é o maior.')
else:
    print('Os números são \033[0;31mIGUAIS\033[m!!!')
