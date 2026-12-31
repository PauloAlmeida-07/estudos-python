''' Faça um programa que leia que leia um número de 0 a 9.999 e mostre na tela, cada um dos digitos separados.
ex: 
digite um numero: 1834
unidade: 4 dezena: 3 centena: 8 milhar 1'''

num = int(input('Digite teu número de 0 a 9.999: '))
u = num // 1 % 10
d = num // 10 % 10
c = num // 100 % 10
m = num // 1000 % 10

print('O número que digitou {} tem\nunidade {}\ndezena {}\ncentena {}\nmilhar {}'.format(num, u, d, c, m))
