'''Crie um programa que leia uma frase qualquer e diga se ela é um palíndromo, desconsiderando os espaços.'''

frase = str(input('Digite a frase: ')).strip().upper()
separa = frase.split()
tudo_junto = ''.join(separa)
inverso = ''

for i in range(len(tudo_junto) - 1, -1, -1):
    inverso += tudo_junto[i]
if inverso == tudo_junto:
    print('Esta frase é um Palindromo. ')
else:
    print('Esta frase não é um Palindromo.')
