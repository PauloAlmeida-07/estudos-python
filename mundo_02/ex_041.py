'''A confederação nacional de natação precisa de um programa que leia o ano de nascimento de um atleta
e mostre sua categoria de acordo com a idade.
- até 9 anos mirim
- até 14 anos infantil
- até 19 anos junior
- até 25 anos sênior 
- acima de 25 anos master'''

from datetime import date

ano_atual = date.today().year
nascimento = int(input('Digite o ano de nascimento do atleta: '))
idade = ano_atual - nascimento

print('Atleta nascido em {} tem {} anos de idade.'.format(nascimento, idade))
if idade <= 9:
    print('Atleta pertence a categoria MIRIM.')
elif idade <= 14:
     print('Atleta pertence a categoria INFANTIL.')
elif idade <= 19:
      print('Atleta pertence a categoria JUNIOR.')
elif idade <= 25:
      print('Atleta pertence a categoria SÊNIOR.')
else:
      print('Atleta pertence a categoria MASTER.')
