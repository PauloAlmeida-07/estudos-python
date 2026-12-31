'''Faça um programa que laia uma frase e mostre:
- Quantas vezes aparece a letra A
- Em que posição ela aparece a primeira vez
- Em que posição ela aparece a última vez '''

frase = str(input('Digite uma frase: ')).strip().upper()
print(' A letra A aparece {} vezes.'.format(frase.count('A')))
print('ELa aparece pela primeira vez na posição {} desta frase.'.format(frase.find('A') + 1))
print('E aparece pela última vez na posição {} da frase digitada.'.format(frase.rfind('A') + 1))

