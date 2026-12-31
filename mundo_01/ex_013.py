#Faça um algoritimo que leia o salário de um funcionário e mostre seu novo salário com aumento de 15%

salario = float(input('Digite o salário do funcionário: R$'))
aumento = salario + (salario * 15 / 100)
print('O salário que era de R${:.2f} , com o aumento de 15% passa a ser de {:.2f} .'.format(salario, aumento))
