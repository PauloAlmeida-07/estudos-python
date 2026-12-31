#crie um algoritimo que leia um número e mostre o seu dobro, triplo e raiz quadrada.
n = int(input('Digite um némero qualquer: '))
print('o número digitado foi {}.'.format(n))
print('O dobro de {} é {}.'.format(n, n*2))
print('Já o triplo de {} é {} e sua raíz quadrada é {:.2f}.'.format(n, n*3, n**(1/2)))
