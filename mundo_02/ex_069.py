'''Crie um programa que leia a idade e o sexo de varias pesoas. A cada pessoa cadastrada, o programa deverá perguntar
se o usuário quer ou não continuar. No final mostre:
- quantas pessoas tem mais de 18 anos.
- quantos homens foram cadastrados
- quantas mulheres tem menos de 20 anos'''


from time import sleep

maior = 0
homens = 0
menor = 0

while True:
    nome = str(input('Digite o nome da pessoa: ')).strip().title()
    idade = int(input('Digite a idade: '))
    sexo = str(input('Digite M para masculino ou F para feminino: ')).upper().strip()[0]
    while sexo not in 'MF':
        sexo = str(input('Digite M para masculino ou F para feminino: ')).upper().strip()[0]
    if idade > 18:
        maior += 1
    if sexo == 'M':
        homens += 1
    if sexo == 'F' and idade < 20:
        menor += 1
    cadastro = str(input('Mais alguma pessoa para cadastrar? (S para sim e N para não): ')).upper().strip()[0]
    while cadastro not in 'SN':
        cadastro = str(input('Mais alguma pessoa para cadastrar? (S para sim e N para não): ')).upper().strip()[0]
    if cadastro == 'N':
        break
print('Encerando programa, aguarde...')
sleep(1)
print('...')
sleep(2)
print('Vamos ao resumo.')
print(f'Foram cadastrados {maior} pessoas maiores de 18.\nE {homens} homens e {menor} mulheres com idade menor a 20 anos.')
