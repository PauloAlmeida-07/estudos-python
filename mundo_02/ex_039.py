'''Faça um programa que leia o ano de nascimento de uma jovem e informe, de acordo com sua idade,
se ele ainda vai se alistar  no serviço militar, se é a hora de se alistar ou se já passou o tempo.
O programa também deverá mostrar o tempo que falta ou que passou do prazo.'''

from datetime import date

ano_atual = date.today().year
nascimento = int(input('Digite o ano de nascimento: '))
idade = ano_atual - nascimento

print('Nascidos em {} tem {} anos de idade.'.format(nascimento, idade))
if idade < 18:
    saldo = 18 - idade
    alistamento = ano_atual + saldo
    print('Faltam {} anos para o seu alistamento.\nVocê deverá ser alistar em {}'.format(saldo, alistamento))
elif idade == 18:
    print('ESTE É O ANO DE SEU ALISTAMENTO!')
else:
    saldo = idade - 18
    alistamento = ano_atual - saldo
    print('Seu alistamento foi a {} anos.\nVocê deveria ter se alistado em {}'.format(saldo, alistamento))
