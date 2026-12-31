'''Crie um programa que leia duas notas de um aluno e calcule sua média,
mostrando uma mensagem no final de acordo com a média atingida:
- abaixo de 5.0 REPROVADO
- entre 5.0 e 6.9 RECUPERAÇÃO
- superior a 7.0 APROVADO'''

print('\033[0;31;47mBOLETIM ESCOLAR\033[m')

n1 = float(input('Primeira nota: '))
n2 = float(input('Segunda nota: '))
media = (n1 + n2) / 2

if media < 5.0:
    print('Aluno \033[0;31mREPROVADO\033[m')
elif media >= 5.0 and media <= 6.9: # tambem podeia escrever assim: if 7 > media >= 5
    print('Aluno em \033[0;31mRECUPERAÇÃO\033[m')
else:
    print('Aluno \033[0;33mAPROVADO!!!\033[m')
