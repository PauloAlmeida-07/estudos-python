''' desenvolver um programa que leia o nome, a idade e o sexo de 4 pessoas e, ao final, mostre:
• A média de idade do grupo.
• O nome do homem mais velho.
• Quantas mulheres têm menos de 20 anos'''


media_1 = 0
mais_velho = 0
velho_homem = ''
tot_mulher20 = 0

for pessoa in range(1, 5):
    nome = str(input('Digite o nome da pessoa: ')).strip()
    idade = int(input('Digite a idade desta pessoa: '))
    sexo = str(input('Digite M para masculino ou F para feminino -> [ M/F ]: ')).strip()
    print('*' * 33)
    media_1 += idade
    if pessoa == 1 and sexo in 'Mm':
        mais_velho = idade
        velho_homem = nome
    if sexo in 'Mm' and idade > mais_velho:
        mais_velho = idade
        velho_homem = nome
    if sexo in 'Ff' and idade < 20:
        tot_mulher20 += 1
media_idade = media_1 / 4
print('A média de idade do grupo é de {}'.format(media_idade))
print('O nome do homem mais velho do grupo é {} e ele tem {} anos de idade.'.format(velho_homem, mais_velho))
print('E ao todo são {} mulheres com menos de 20 anos de idade.'.format(tot_mulher20))


