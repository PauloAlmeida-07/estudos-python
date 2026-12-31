'''Escreva um programa que pergunte a quantidade de Km percorridos por um carro alugado e a quantidade
de dias pelos quais ele foi alugado.Calcule o preço a pagar, 
sabendo que o carro custa R$60 por dia e R$00,15 por Km rodado. '''

percorrido = float(input('Digite a quantidade de km percorrido: '))
aluguel = int(input('Digite a quantidade de dias que o carro foi alugado: '))
diaria = (aluguel * 60) + (percorrido * 0.15) 
print('Voçê alugou o carro por {} dias e  percorreu {}km.\n o valor a ser pago é de R${:.2f}'.format(aluguel, percorrido, diaria))
