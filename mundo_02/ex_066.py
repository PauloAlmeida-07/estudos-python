'''Crie um programa que leia vários números inteiros pelo teclado. O programa só vai parar quando o usuário digitar o valor 999,
que é a condição de parada. No final,
mostre quantos números foram digitados e qual foi a soma entre eles (desconsiderando o flag)'''

from time import sleep
n_digitados = 0
soma = 0
while True:
    n = int(input('Digite um número: (999 para encerrar o programa.) '))
    if n == 999:
        break
    soma += n
    n_digitados += 1
print(f'Encerrando programa...\nAguarde os resultados.')
sleep(2)
print(f'Você digitou {n_digitados} e a soma entre eles é de {soma}.')
