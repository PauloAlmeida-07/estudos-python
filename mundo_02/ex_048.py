'''Faça um programa que calcule a soma entre todos os números ímpares que
são múltiplos de três e que se encontram no intervalo de 1 até 500.'''

impares = 0
contador = 0
for i in range(1, 500, 2):
    if i % 3 == 0:
        contador += 1
        impares += i
        print(i, end=' ')
print('\nEsses são os números impares múltiplos de três em um intervalo de 1 a 500.')
print('A soma de todos os números ímpares multiplos de 3 é {}'.format(impares))
print('Foram emcontrados {} númreros nessa lista.'.format(contador))

