''' Crie um programa que leia o nome completo de uma pessoa e mostre:
- O nome com todas as letras maiúsculas e minúsculas.
- Quantas letras ao todo. (sem considerar espaços).
- Quantas letras tem o primeiro nome.'''

nome = str(input('Digite seu nome completo: ')).strip()
maiusculo = nome.upper()
minusculo = nome.lower()
sem_espacos = len(nome) - nome.count(' ')
primeiro = nome.split()
primeiro_n = len(primeiro[0])


print('Seu nome em maiúsculo é {}\nEm minúsculo é {}'.format(maiusculo, minusculo))
print('Ao todo seu nome tem {} letras'.format(sem_espacos))
print('Teu primeiro nome tem {} letras.'.format(primeiro_n)) # OU print('Seu primeiro nome tem {} letras.'.format(nome.find(' ')))

