'''Faça um programa que leia o sexo de uma pessoa, mas só aceite os valores M ou F.
Caso esteja errado, peça a digitação novamente até ter um valor que satisfaça a condição.'''

print('Qual seu sexo?')
sexo = str(input('Digite M para masculino ou F para feminino: ')).upper().strip()
while sexo not in 'MF':
    print('Opção inválida! Digite M ou F.')
    sexo = str(input('Digite M para masculino ou F para feminino: ')).upper().strip()
if sexo == 'F':
    print('Você é do sexo FEMININO.')
elif sexo == 'M':
    print('Você é do sexo MASCULINO.')
