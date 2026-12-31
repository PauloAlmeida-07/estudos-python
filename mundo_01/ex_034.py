'''Escreva um programa que pergunte o salário de um funcionário e calcule o valor do seu aumento.
Para funcionários superiores a R$1.250,00, calcule um amento de 10%.
Para funcionários inferiores ou iguais, o aumento é de 15%.'''

salario = float(input('Digite o salário do funcionário: R$'))
if salario <= 1250:
    novo = salario + (salario * 15 / 100)
else:
    novo = salario + (salario * 10 / 100)
print('O salário que era de R${:.2f} passa a ser R${:.2f}'.format(salario, novo))