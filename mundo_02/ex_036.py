'''escreva um programa para aprovar o empréstimo bancário para a compra de iuma casa.
pergunte o valor da casa, o salário do comprador e em quantos anos ele vai pagar.
A prestação mensal não pode exceder 30% do salário ou então o empréstimo será negado.'''

print('\033[0;31;46mEMPRÉSTIMO BANCÁRIO\033[m')
print('*' * 40)

casa = float(input('digite o valor da casa: R$'))
salario = float(input('digite seu salário: R$'))
anos = int(input('quantidade de anos que desejar pagar o imóvel: '))
prestacao = casa / (anos * 12)
minimo_salario = salario * 30 / 100

print('Um imóvel no valor de R${:.2f} com o pagamento em {} anos, a prestação será de R${:.2f}'.format(casa, anos, prestacao))
if prestacao > minimo_salario:
    print('EMPRÉSTIMO NEGADO!')
else:
    print('EMPRESTIMO LIBERADO!!!')
    